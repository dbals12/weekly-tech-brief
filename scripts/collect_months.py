#!/usr/bin/env python3
"""월 단위 회고용 Hacker News 수집기.

지정한 달마다 HN 인기 글(점수순, 상위 글은 댓글 포함)을 모아
data/<out>/hn-<YYYY-MM>.json 에 저장한다. RSS는 과거 글을 주지 않으므로 수집하지 않는다.

사용법: python3 scripts/collect_months.py 2026-09 2026-10 2026-11 --out retro-2026-09-11
"""
import argparse
import datetime as dt
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from collect import ROOT, collect_hn  # noqa: E402


def month_range(ym):
    y, m = map(int, ym.split("-"))
    start = dt.datetime(y, m, 1, tzinfo=dt.timezone.utc)
    end = dt.datetime(y + (m == 12), m % 12 + 1, 1, tzinfo=dt.timezone.utc)
    return int(start.timestamp()), int(end.timestamp())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("months", nargs="+", help="YYYY-MM")
    ap.add_argument("--out", required=True, help="data/ 아래 폴더 이름")
    args = ap.parse_args()

    base = json.loads((ROOT / "config/sources.json").read_text())["hackernews"]
    # 한 달치라 주간보다 문턱을 높인다
    cfg = dict(base, front_min_points=300, front_limit=200, keyword_min_points=100,
               comments_for_top=20, comments_per_story=4)
    out_dir = ROOT / "data" / args.out
    out_dir.mkdir(parents=True, exist_ok=True)
    for ym in args.months:
        errors = []
        since, until = month_range(ym)
        hn = collect_hn(cfg, since, errors, until)
        (out_dir / f"hn-{ym}.json").write_text(json.dumps(
            {"month": ym, "count": len(hn), "errors": errors, "hackernews": hn},
            ensure_ascii=False, indent=1))
        print(json.dumps({"month": ym, "hackernews": len(hn), "errors": len(errors)}))


if __name__ == "__main__":
    main()
