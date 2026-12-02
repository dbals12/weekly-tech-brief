# Weekly Tech Brief

Salesforce 개발자를 위한 주간 테크 트렌드 리포트. 매주 토요일 09:00 KST에 Claude 클라우드 루틴이 실행된다.

- 웹: https://dbals12.github.io/weekly-tech-brief/
- 소스: Hacker News(Algolia API), Reddit, Salesforce·기술 블로그 RSS, X(웹 검색으로 간접 수집)
- 배포: GitHub Pages(본체) → Notion 아카이브 → Slack 요약

## 구조
| 경로 | 역할 |
|---|---|
| `CLAUDE.md` | 에이전트 작업 지침 (수집 → 선별 → 심층 분석 → 배포) |
| `config/profile.md` | 독자 프로필. 수정하면 "업무 적용" 섹션에 반영됨 |
| `config/sources.json` | 서브레딧, RSS, HN 키워드, X 관찰 계정 |
| `config/delivery.json` | Pages URL, Slack 채널, Notion DB 이름 |
| `scripts/collect.py` | 원천 데이터 수집 (표준 라이브러리만 사용) |
| `scripts/build_index.py` | 지난 호 목록 페이지 생성 |
| `templates/report.html` | 리포트 골격 |
| `docs/` | GitHub Pages 루트 |
| `data/<주차>/selection.json`, `data/keywords.json` | 선정 기록, 키워드 추이 |

## Reddit API (선택)
비인증 접근은 차단되므로, https://www.reddit.com/prefs/apps 에서 "script" 앱을 만든 뒤
`REDDIT_CLIENT_ID`, `REDDIT_CLIENT_SECRET`을 루틴 환경변수로 넣으면 점수 기반으로 정확히 수집한다.
없으면 에이전트가 웹 검색으로 보완한다.

## 로컬 실행
```bash
python3 scripts/collect.py && python3 scripts/build_index.py
```
