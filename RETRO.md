# 월 단위 회고 리포트 지침 (1회성)

주간 리포트를 받기 전에, 독자가 **배경지식과 판단 기준**을 갖추도록 지난 3개월(2026년 9월, 10월, 11월)을 월 단위로 돌아보는 리포트를 만든다.

`CLAUDE.md`의 **원칙**, **쉽게 쓰기**, **판단 라벨** 규칙과 Notion·Slack **절대 규칙**을 그대로 따른다. 이 파일은 그 위에 회고에만 해당하는 내용을 더한다. 독자 정보는 `config/profile.md`, 사다리와 실습 경로는 `config/ladders.json`에 있다.

## 독자가 이 리포트로 얻어야 하는 것
1. 지난 3개월 동안 무엇이 화제였고, **그중 무엇이 지금(12월)까지 이어지는지**
2. 각 토픽이 **사다리 몇 단계 이야기인지**, 그래서 왜 지금 바로 적용이 어려운지, 먼저 필요한 칸은 무엇인지
3. 그래서 **무엇부터 시작하면 되는지** (첫 8주)

## 절차

### 1. 수집
```bash
python3 scripts/collect_months.py 2026-09 2026-10 2026-11 --out retro-2026-09-11
```
- `data/retro-2026-09-11/hn-<월>.json`에 달마다 HN 인기 글이 저장된다(점수순, 상위 20개는 댓글 포함).
- RSS는 과거 글을 주지 않으므로 WebSearch로 보완한다. 달마다 다음을 검색한다.
  - 개발·DevOps: 그 달의 주요 출시, 보안 사고, 클라우드 장애, 개발 도구 발표
  - 에이전트·AI 활용: 모델 출시, coding agent(Claude Code, Codex, Cursor, OpenCode 등) 변화, MCP·Skills 등 활용 방식 변화
  - Salesforce: 이벤트(Dreamforce 등)와 발표, 릴리즈(Winter '27 등), 지원 종료, 가격 변화, Agentforce·Agentforce Vibes·개발 도구 소식. Salesforce Ben, Salesforce Developers Blog, Salesforce 뉴스룸, 릴리즈 노트를 우선한다.
- 날짜는 반드시 확인한다. 그 달에 일어난 일만 그 달에 넣는다.

### 2. 선별
- 달마다 세 분류로 나눈다.
  - 🛠 개발 · DevOps: 3~4개
  - 🤖 에이전트 · AI 활용 방식: 4~5개
  - ☁️ Salesforce: 3~4개
- 화제성(HN 점수·댓글, 여러 매체 동시 보도)과 독자 관련성(Salesforce 개발자, OpenCode·Agentforce Vibes 사용자)을 함께 본다.
- 같은 주제가 여러 달에 걸쳐 있으면 처음 크게 터진 달에 넣고, "지금도 유효한가"와 "이어진 것" 섹션에서 흐름을 보여준다.

### 3. 깊게 읽기
- 선정 토픽은 원문을 WebFetch로 읽고, HN 토론이 있으면 상위 댓글(hn-*.json의 top_comments 또는 토론 페이지)도 읽는다.
- **지금도 유효한가?**: 12월 현재 기준 후속을 검색해서 "계속 이어짐 / 잠잠해짐 / 뒤집힘" 중 하나와 근거를 적는다.

### 4. 사다리 위치
- 모든 토픽에 `config/ladders.json` 기준 사다리 위치를 붙인다(예: `DevOps 7단계`, `AI 6단계`). 사다리와 직접 관계없는 토픽(시장, 회사 소식 등)은 붙이지 않는다.
- **이걸 쓰려면** 칸에 먼저 필요한 아래 칸을 적는다. 독자의 현재 위치는 `ladders.json`의 `position`이다(개인 DevOps 1, AI 1. 업무 DevOps는 미확인).
- "내 위치" 섹션의 두 사다리는 `ladders.json`의 단계를 그대로 그린다. 현재 위치 칸에 `class="here"`, 요즘 뉴스가 몰린 칸에 `class="news"`를 붙인다. 목록은 1단계가 아래에 오도록 CSS가 뒤집어 보여주므로 HTML에는 1단계부터 순서대로 쓴다.

### 5. 작성
- `templates/retro.html` 구조와 클래스명을 그대로 따라 `docs/retro/2026-09-11.html`을 만든다. `{{...}}`와 템플릿 주석이 남지 않게 한다.
- **3개월 큰 흐름**: 3~5개. 월을 가로지르는 흐름이다.
- **이어진 것 · 사라진 것**: 각 3~5개. 판단 기준을 익히는 연습이 되도록 왜 이어졌고 왜 사라졌는지 쓴다.
- **지금 시작한다면: 첫 8주**: `ladders.json`의 `practice_path` 1~8번을 그대로 보여주고, 각 과제가 3개월 흐름의 어떤 토픽과 이어지는지 한 줄씩 붙인다. 과제 순서는 바꾸지 않는다.
- 용어 사전 10~15개. 기초 개념은 `../guide/map.html#<anchor>`로 링크한다(anchor는 `config/curriculum.json` 참고).
- `data/progress.json`은 건드리지 않는다.

### 6. 기록 및 배포
```bash
python3 scripts/build_index.py
python3 -c "import html.parser; html.parser.HTMLParser().feed(open('docs/retro/2026-09-11.html').read())"
```
- `data/retro-2026-09-11/selection.json`에 선정 토픽을 저장한다(월, 분류, 제목, URL, 사다리 위치, 판단 라벨).
- 커밋하고 main에 push한다: `git add -A && git commit -m "retro: 2026-09~11" && git push origin HEAD:main`
- URL: `<pages_base_url>/retro/2026-09-11.html`

### 7. Notion
- `Weekly Tech Brief` 데이터베이스에 페이지 1개를 추가한다. `이름`은 헤드라인, `주차`는 `회고 2026-09~11`, `웹 리포트`는 위 URL.
- 본문: 웹 리포트 북마크 → 3개월 큰 흐름 → 월별 토픽 제목과 쉽게 말하면 한 줄(월별 토글) → 이어진 것·사라진 것 → 첫 8주(체크박스).
- 같은 `주차` 값의 페이지가 있으면 새로 만들지 않고 갱신한다.

### 8. Slack
- `CLAUDE.md` 8단계의 절대 규칙 그대로, 본인 DM으로 1통만 보낸다.
```
🔙 *9~11월 회고* — <헤드라인>
<3개월 큰 흐름 3줄>
🪜 지금 위치: DevOps 1단계 · AI 1단계 → 첫 한 칸: <practice_path 1번>
🔗 웹 리포트: <URL>   📚 Notion: <URL>
```

### 9. 최종 출력
수집 건수, 선정 토픽 수(월·분류별), 리포트 URL, Notion URL, Slack 전송 여부, 실패와 보완 내역.
