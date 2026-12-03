#!/usr/bin/env python3
"""docs/reports/*.html 을 훑어 docs/index.html(지난 호 목록)을 다시 만든다.

각 리포트의 <title>과 <meta name="description">을 읽어 목록에 쓴다.
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def meta(path):
    s = path.read_text(encoding="utf-8")
    title = re.search(r"<title>(.*?)</title>", s, re.S)
    desc = re.search(r'<meta name="description" content="(.*?)"', s, re.S)
    return (html.unescape(title.group(1).strip()) if title else path.stem,
            html.unescape(desc.group(1).strip()) if desc else "")


def main():
    reports = sorted((DOCS / "reports").glob("*.html"), reverse=True)
    retros = sorted((DOCS / "retro").glob("*.html"), reverse=True) if (DOCS / "retro").exists() else []
    retro_links = "".join(f'<a href="retro/{r.name}">🔙 {html.escape(meta(r)[0])}</a>' for r in retros)
    rows = []
    for i, p in enumerate(reports):
        title, desc = meta(p)
        badge = '<span class="badge">최신</span>' if i == 0 else ""
        rows.append(
            f'<li><a href="reports/{p.name}"><span class="wk">{html.escape(p.stem)}</span>'
            f'<span class="t">{html.escape(title)}{badge}</span>'
            f'<span class="d">{html.escape(desc)}</span></a></li>')
    page = f"""<!doctype html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Weekly Tech Brief</title>
<link rel="stylesheet" href="assets/style.css">
</head><body>
<main class="wrap">
<header class="masthead"><p class="eyebrow">Salesforce 개발자를 위한 주간 테크 트렌드</p>
<h1>Weekly Tech Brief</h1>
<p class="lede">Hacker News · Reddit · X · Salesforce 소식에서 한 주 동안 화제가 된 내용을 골라 정리합니다.</p></header>
<nav class="guide-nav" aria-label="가이드"><a href="guide/map.html">📍 AI 개발 기초 지도</a><a href="guide/my-workflow.html">🧭 나의 AI 업무 방식 v0</a>{retro_links}</nav>
<ol class="archive">{''.join(rows) or '<li class="empty">아직 발행된 리포트가 없습니다.</li>'}</ol>
</main></body></html>
"""
    (DOCS / "index.html").write_text(page, encoding="utf-8")
    print(f"index: {len(reports)} reports")


if __name__ == "__main__":
    main()
