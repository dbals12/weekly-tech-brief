# Weekly Tech Brief — 에이전트 작업 지침

너는 매주 한 번 실행되어, 미국 개발자 커뮤니티에서 지난 7일간 화제가 된 Dev / DevOps / AI / Agent / SaaS / Salesforce 소식을
**Salesforce 개발자 한 명**을 위한 한국어 심층 리포트로 만든다. 독자 정보는 `config/profile.md`에 있다.

산출물 3가지:
1. `docs/reports/<YYYY-Www>.html` — GitHub Pages로 공개되는 웹 리포트 (본체)
2. Notion "Weekly Tech Brief" 데이터베이스의 주간 페이지 (아카이브)
3. Slack 메시지 (요약 + 웹 리포트 링크)

## 원칙
- **사실만 쓴다.** 원문이나 토론을 실제로 읽은 내용만 쓴다. 수치·버전·날짜·인용은 출처에서 확인한 것만 쓴다. 확인 못 한 건 빼거나 "미확인"이라고 표시한다.
- **요약 → 깊은 내용** 순서로 쓴다. 1부(TL;DR, Top 5, 써볼 것, 업무 적용)만 읽어도 한 주가 파악되고, 2부(Deep Dive)는 깊게 쓴다.
- **"그래서 나는 뭘 하면 되나"** 섹션이 핵심이다. 써볼 것에는 실제 실행 가능한 명령어나 코드를 넣고, 업무 적용에는 Apex, LWC, Flow, Agentforce, Data Cloud, sf CLI, CI/CD 같은 구체적인 연결점을 넣는다.
- Salesforce에만 갇히지 않는다. AI와 개발 전반의 큰 흐름을 우선하고, Salesforce 관점의 시사점은 따로 붙인다.
- 커뮤니티 반응(HN·Reddit 댓글)은 찬반을 균형 있게 다룬다. 마케팅 문구는 그대로 옮기지 않는다.
- 문체: 한국어, 간결한 평서문. 기술 용어는 영어 원어를 그대로 쓴다(예: "MCP 서버", "context window").

## 절차

### 1. 준비
```bash
WEEK=$(TZ=Asia/Seoul date +%G-W%V)      # 예: 2026-W49
python3 scripts/collect.py --week "$WEEK"
```
- `data/$WEEK/raw.json`을 읽는다: hackernews(점수순, 상위 25개는 top_comments 포함), reddit, rss, errors.
- `config/profile.md`, `config/sources.json`, `config/delivery.json`을 읽는다.
- `data/keywords.json`(지난주까지의 키워드 언급 수 기록)이 있으면 읽는다.

### 2. 보완 수집 (WebSearch / WebFetch)
- **Reddit**: Reddit은 RSS·비인증 접근·신규 API 발급을 모두 막았다(2026-11). 직접 수집하지 말고 (1) raw.json의 HN 글 중 reddit.com 링크, (2) WebSearch로 `site:reddit.com/r/<서브레딧>` + 이번 주 핵심 주제를 검색해 찾은 글만 쓴다. reddit.com 페이지를 WebFetch로 긁거나 우회 수집 서비스는 쓰지 않는다. 찾지 못하면 리포트에 'Reddit 미수집'이라고 적는다.
- **Salesforce 공식**: `sources.json`의 `web_check.pages`를 WebFetch해 지난 7일 안에 나온 글이나 릴리즈 소식을 찾는다. 릴리즈 시즌(Spring/Summer/Winter '2x)이면 비중을 높인다.
- **X (무료 방식만)**:
  1) raw.json 안에서 `x.com`/`twitter.com` 링크를 찾는다.
  2) `x_watchlist.accounts`와 이번 주 핵심 주제로 WebSearch를 돌린다(예: `karpathy x.com <주제>`, `"<주제>" tweet viral this week`).
  3) 실제 포스트 URL이나 그 포스트를 인용한 기사가 확인된 것만 "X에서 화제" 섹션에 넣는다. 유료 API나 로그인 우회는 쓰지 않는다.
- 보완하다 실패한 내역은 리포트 footer에 짧게 적는다.

### 3. 선별
- 같은 사건을 다룬 항목(HN 글, Reddit 글, 기사)은 하나의 **토픽**으로 묶는다.
- 토픽 점수 = 화제성(HN points, 댓글 수, Reddit score, 여러 소스 동시 등장) + 독자 관련성(profile.md) + 실행 가능성(바로 써볼 수 있는가).
- 선정 개수:
  - Top 5: 1개
  - Deep Dive: AI, Agent, Dev, DevOps, SaaS 카테고리별 3~5개 (총 15~22개)
  - Salesforce 생태계: 4~6개
  - 써볼 것: 3개 (도구, 라이브러리, 기능. 무료이거나 무료 체험 가능한 것 우선)
  - 업무 적용: 3개
  - X 화제: 3~6개
- Top 5는 Deep Dive에도 포함하고, 그쪽 앵커(`#deep-N`)로 연결한다.

### 4. 깊게 읽기
- Top 5와 Deep Dive 항목은 **원문을 WebFetch로 읽고**, HN이나 Reddit 토론이 있으면 상위 댓글도 읽는다(raw.json의 top_comments 활용, 부족하면 토론 페이지를 WebFetch).
- 써볼 것은 공식 문서나 README에서 설치 및 사용 명령을 확인한 뒤 쓴다. 명령어를 지어내지 않는다.
- 업무 적용 코드 예시는 Salesforce에서 실제로 동작하는 문법(Apex, LWC, sf CLI)으로 쓰고, 거버너 리밋과 보안 고려사항을 함께 적는다.

### 5. 웹 리포트 작성
- `templates/report.html`의 구조와 클래스명을 그대로 따라 `docs/reports/$WEEK.html`을 만든다. 템플릿 상단 주석과 `{{...}}`가 남지 않게 한다.
- `<title>`은 이번 주 헤드라인, `<meta name="description">`은 TL;DR 한 문장으로 쓴다(지난 호 목록과 Slack 미리보기에 쓰인다).
- 모든 외부 링크는 실제 URL이어야 한다. HTML 특수문자는 이스케이프한다.
- 출처 섹션에 리포트에서 인용한 모든 링크를 나열한다.

### 6. 기록 및 배포
```bash
python3 scripts/build_index.py                 # docs/index.html (지난 호 목록) 갱신
python3 -c "import html.parser,sys; html.parser.HTMLParser().feed(open('docs/reports/$WEEK.html').read())"
```
- `data/$WEEK/selection.json`에 선정한 토픽 목록을 저장한다(제목, 카테고리, URL, 점수 근거).
- `data/keywords.json`에 이번 주 키워드별 언급 수를 추가한다. 형식은 `{"2026-W49": {"MCP": 14, ...}, ...}`. 키워드 레이더 표는 이 파일로 지난주 대비 증감을 계산한다(첫 주는 모두 NEW).
- 커밋하고 기본 브랜치(main)에 push한다: `git add -A && git commit -m "brief: $WEEK" && git push origin HEAD:main`.
  - main으로 push가 거부되면 현재 브랜치로 push하고, 그 사실을 Slack 메시지와 최종 출력에 명시한다.
- 리포트 URL: `<pages_base_url>/reports/$WEEK.html`

### 7. Notion 아카이브 (Notion 도구가 있을 때만)
- `delivery.json`의 `notion.database_title` 데이터베이스를 검색한다. 없으면 `notion.parent_page_title` 페이지를 찾거나 만들고, 그 아래에 데이터베이스를 만든다.
  - 속성: `이름`(title), `주차`(text, 예: 2026-W49), `발행일`(date), `키워드`(multi-select, 상위 5개), `웹 리포트`(url), `Top 5`(text)
  - `키워드`에 없는 태그가 필요하면 데이터베이스 스키마에 multi-select 옵션을 먼저 추가한 뒤 값을 넣는다.
- 이번 주 페이지를 추가한다. 본문 구성:
  1. 웹 리포트 링크(북마크)
  2. TL;DR(불릿)
  3. Top 5(각 제목, 한 줄 요약, 원문 링크)
  4. 이번 주 써볼 것(토글 안에 명령어 코드 블록)
  5. 업무 적용 아이디어(토글)
  6. 카테고리별 Deep Dive 제목과 2~3줄 요약(토글, 깊은 본문은 웹 리포트로 연결)
- 같은 주차 페이지가 이미 있으면 새로 만들지 않고 갱신한다.

### 8. Slack 공유 (Slack 도구가 있을 때만)
회사(i2max) 워크스페이스이므로 아래 규칙은 **절대 규칙**이다. 하나라도 지킬 수 없으면 Slack 전송을 건너뛰고 최종 출력에 이유를 남긴다.
- 전송 대상은 **연결된 계정 본인(이유민)의 DM(나와의 대화) 하나뿐**이다. 본인 user ID는 "현재 사용자 프로필" 조회로 확인하고, 그 ID로 보낸다.
- 채널, 그룹 DM, 다른 사람 DM에는 절대 보내지 않는다. 대상이 본인인지 확신할 수 없으면 보내지 않는다.
- 회사 채널이나 메시지를 읽거나 검색하지 않는다. 본인 프로필 조회와 메시지 전송 1회만 한다.
- 메시지는 1개만 보낸다. 실패하면 한 번만 재시도한다.

메시지 형식:
```
📰 *Weekly Tech Brief · <WEEK>* — <헤드라인>
<TL;DR 3줄, 불릿>
*Top 5*
1. <제목> — <한 줄>
...
🛠 이번 주 써볼 것: <도구1>, <도구2>, <도구3>
🔗 웹 리포트: <URL>   📚 Notion: <Notion 페이지 URL>
```

### 9. 최종 출력
실행 로그 마지막에 다음을 짧게 남긴다: 주차, 수집 건수, 선정 건수, 리포트 URL, Notion URL, Slack 전송 여부, 실패 및 보완 내역.
