#!/usr/bin/env python3
"""주간 브리핑용 원천 데이터 수집기 (표준 라이브러리만 사용).

Hacker News(Algolia API), Reddit(top of week), RSS/Atom 피드를 모아
data/<YYYY-Www>/raw.json 에 저장한다. 소스 하나가 실패해도 전체는 계속 진행하고,
실패 내역은 raw.json의 "errors"에 남긴다 (에이전트가 웹 검색으로 보완).

사용법: python3 scripts/collect.py [--week 2026-W49]
"""
import argparse
import base64
import datetime as dt
import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UA = "weekly-tech-brief/1.0 (personal newsletter bot)"
TIMEOUT = 20


def fetch(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return r.read()


def fetch_json(url):
    return json.loads(fetch(url))


def strip_html(s, limit=600):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = html.unescape(re.sub(r"\s+", " ", s)).strip()
    return s[:limit]


# ---------------------------------------------------------------- Hacker News
def hn_search(params):
    url = "https://hn.algolia.com/api/v1/search?" + urllib.parse.urlencode(params)
    return fetch_json(url).get("hits", [])


def hn_item(hit, keyword=None):
    oid = hit["objectID"]
    return {
        "source": "hackernews",
        "id": oid,
        "title": hit.get("title"),
        "url": hit.get("url") or f"https://news.ycombinator.com/item?id={oid}",
        "discussion_url": f"https://news.ycombinator.com/item?id={oid}",
        "points": hit.get("points") or 0,
        "comments": hit.get("num_comments") or 0,
        "created_at": hit.get("created_at"),
        "matched_keyword": keyword,
    }


def hn_top_comments(story_id, n):
    try:
        item = fetch_json(f"https://hn.algolia.com/api/v1/items/{story_id}")
    except Exception:
        return []
    kids = [c for c in item.get("children", []) if c.get("text")]
    # Algolia는 points를 주지 않으므로 답글 수가 많은 댓글을 대표 의견으로 본다
    kids.sort(key=lambda c: len(c.get("children", [])), reverse=True)
    return [
        {"author": c.get("author"), "replies": len(c.get("children", [])),
         "text": strip_html(c.get("text"), 500)}
        for c in kids[:n]
    ]


def collect_hn(cfg, since_ts, errors):
    items = {}
    try:
        for h in hn_search({
            "tags": "story",
            "numericFilters": f"created_at_i>{since_ts},points>{cfg['front_min_points']}",
            "hitsPerPage": cfg["front_limit"],
        }):
            items[h["objectID"]] = hn_item(h)
    except Exception as e:
        errors.append(f"hn front: {e}")

    for kw in cfg["keywords"]:
        try:
            for h in hn_search({
                "query": kw, "tags": "story", "hitsPerPage": 20,
                "numericFilters": f"created_at_i>{since_ts},points>{cfg['keyword_min_points']}",
            }):
                items.setdefault(h["objectID"], hn_item(h, kw))
        except Exception as e:
            errors.append(f"hn keyword '{kw}': {e}")

    ranked = sorted(items.values(), key=lambda x: x["points"], reverse=True)
    top = ranked[: cfg["comments_for_top"]]
    with ThreadPoolExecutor(8) as ex:
        for story, comments in zip(top, ex.map(
                lambda s: hn_top_comments(s["id"], cfg["comments_per_story"]), top)):
            story["top_comments"] = comments
    return ranked


# ---------------------------------------------------------------- Reddit
# 비인증 JSON(www.reddit.com/*.json)은 차단되므로 쓰지 않는다.
# REDDIT_CLIENT_ID/REDDIT_CLIENT_SECRET 환경변수가 있으면 공식 OAuth API(앱 전용 토큰),
# 없으면 공개 RSS를 순차·저속으로 요청한다. 둘 다 실패하면 에이전트가 웹 검색으로 보완.
def reddit_token():
    cid, secret = os.environ.get("REDDIT_CLIENT_ID"), os.environ.get("REDDIT_CLIENT_SECRET")
    if not (cid and secret):
        return None
    req = urllib.request.Request(
        "https://www.reddit.com/api/v1/access_token",
        data=b"grant_type=client_credentials",
        headers={"User-Agent": UA,
                 "Authorization": "Basic " + base64.b64encode(f"{cid}:{secret}".encode()).decode()})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.loads(r.read())["access_token"]


def reddit_api(sub, limit, token):
    req = urllib.request.Request(
        f"https://oauth.reddit.com/r/{sub}/top?t=week&limit={limit}&raw_json=1",
        headers={"User-Agent": UA, "Authorization": f"bearer {token}"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        children = json.loads(r.read())["data"]["children"]
    out = []
    for c in children:
        d = c["data"]
        if d.get("stickied"):
            continue
        out.append({
            "source": "reddit", "subreddit": sub, "id": d["id"],
            "title": d["title"],
            "url": d.get("url_overridden_by_dest") or f"https://www.reddit.com{d['permalink']}",
            "discussion_url": f"https://www.reddit.com{d['permalink']}",
            "points": d.get("score", 0), "comments": d.get("num_comments", 0),
            "selftext": (d.get("selftext") or "")[:800],
            "flair": d.get("link_flair_text"),
            "created_at": dt.datetime.fromtimestamp(d["created_utc"], dt.timezone.utc).isoformat(),
        })
    return out


def reddit_rss(sub, limit):
    raw = fetch(f"https://www.reddit.com/r/{sub}/top/.rss?t=week&limit={limit}",
                accept="application/atom+xml")
    return [dict(e, source="reddit", subreddit=sub, points=None,
                 discussion_url=e["url"]) for e in parse_feed(raw, None)[:limit]]


def collect_reddit(cfg, errors):
    try:
        token = reddit_token()
    except Exception as e:
        errors.append(f"reddit oauth: {e}")
        token = None
    posts = []
    for cat, subs in cfg["subreddits"].items():
        for sub in subs:
            try:
                got = reddit_api(sub, cfg["limit_per_sub"], token) if token \
                    else reddit_rss(sub, cfg["limit_per_sub"])
            except Exception as e:
                errors.append(f"reddit r/{sub} ({'api' if token else 'rss'}): {e}")
                if "429" in str(e) and not token:
                    errors.append("reddit: rate limited, 나머지 서브레딧은 웹 검색으로 보완 필요")
                    return posts
                got = []
            for p in got:
                p["category_hint"] = cat
            posts += got
            time.sleep(1 if token else 4)
    return posts


# ---------------------------------------------------------------- RSS / Atom
ATOM = "{http://www.w3.org/2005/Atom}"


def parse_date(s):
    if not s:
        return None
    s = s.strip()
    for fmt in ("%a, %d %b %Y %H:%M:%S %z", "%a, %d %b %Y %H:%M:%S %Z"):
        try:
            d = dt.datetime.strptime(s, fmt)
            return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
        except ValueError:
            pass
    try:
        d = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
        return d if d.tzinfo else d.replace(tzinfo=dt.timezone.utc)
    except ValueError:
        return None


def parse_feed(raw, since):
    root = ET.fromstring(raw)
    out = []
    for it in root.iter("item"):  # RSS 2.0
        d = parse_date(it.findtext("pubDate") or it.findtext("{http://purl.org/dc/elements/1.1/}date"))
        out.append({"title": strip_html(it.findtext("title"), 300), "url": (it.findtext("link") or "").strip(),
                    "summary": strip_html(it.findtext("description")), "date": d})
    for it in root.iter(f"{ATOM}entry"):  # Atom
        link = it.find(f"{ATOM}link[@rel='alternate']")
        if link is None:
            link = it.find(f"{ATOM}link")
        d = parse_date(it.findtext(f"{ATOM}published") or it.findtext(f"{ATOM}updated"))
        out.append({"title": strip_html(it.findtext(f"{ATOM}title"), 300),
                    "url": link.get("href") if link is not None else "",
                    "summary": strip_html(it.findtext(f"{ATOM}summary") or it.findtext(f"{ATOM}content")),
                    "date": d})
    if since:
        out = [e for e in out if e["date"] and e["date"] >= since]
    for e in out:
        e["created_at"] = e.pop("date").isoformat() if e.get("date") else None
    return out


def collect_rss(cfg, since, errors):
    jobs = [(cat, url) for cat, urls in cfg.items() for url in urls]

    def one(job):
        cat, url = job
        try:
            entries = parse_feed(fetch(url, accept="application/rss+xml, application/xml"), since)
        except Exception as e:
            errors.append(f"rss {url}: {e}")
            return []
        host = urllib.parse.urlparse(url).netloc
        return [dict(e, source="rss", feed=host, category_hint=cat) for e in entries]

    with ThreadPoolExecutor(8) as ex:
        return [e for entries in ex.map(one, jobs) for e in entries]


# ---------------------------------------------------------------- main
def iso_week(d):
    y, w, _ = d.isocalendar()
    return f"{y}-W{w:02d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--week", help="출력 폴더 이름 (기본: 오늘 기준 ISO 주차)")
    args = ap.parse_args()

    cfg = json.loads((ROOT / "config/sources.json").read_text())
    now = dt.datetime.now(dt.timezone.utc)
    since = now - dt.timedelta(days=cfg["lookback_days"])
    week = args.week or iso_week(now)
    errors = []

    hn = collect_hn(cfg["hackernews"], int(since.timestamp()), errors)
    reddit = collect_reddit(cfg["reddit"], errors)
    rss = collect_rss(cfg["rss"], since, errors)

    out_dir = ROOT / "data" / week
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = {
        "week": week,
        "window": {"from": since.isoformat(), "to": now.isoformat()},
        "counts": {"hackernews": len(hn), "reddit": len(reddit), "rss": len(rss)},
        "errors": errors,
        "hackernews": hn,
        "reddit": sorted(reddit, key=lambda p: p["points"] or 0, reverse=True),
        "rss": rss,
    }
    (out_dir / "raw.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1))
    print(json.dumps({"week": week, "counts": payload["counts"], "errors": len(errors)}, ensure_ascii=False))
    for e in errors:
        print("  !", e, file=sys.stderr)


if __name__ == "__main__":
    main()
