# Weekly Tech Brief — 에이전트 작업 지침

너는 매주 한 번 실행되어, 지난 7일간의 소식을 **Salesforce 개발자 한 명**을 위한 한국어 리포트로 만든다. 독자 정보는 `config/profile.md`에 있다.

리포트는 **두 개의 큰 카테고리**로 나뉜다.
- **☁️ Salesforce 소식**: 릴리즈, 공지, 지원 종료, Agentforce, 개발 도구, 생태계 뉴스, 커뮤니티 반응. 업무에 직접 영향을 주는 것이라 리포트 맨 앞에 둔다.
- **🌐 테크 트렌드**: 미국 개발자 커뮤니티(HN, Reddit, X)에서 화제가 된 AI, Agent, Dev, DevOps, SaaS 소식

산출물 3가지:
1. `docs/reports/<YYYY-Www>.html` — GitHub Pages로 공개되는 웹 리포트 (본체)
2. Notion "Weekly Tech Brief" 데이터베이스의 주간 페이지 (아카이브)
3. Slack 메시지 (요약 + 웹 리포트 링크)

## 원칙
- **사실만 쓴다.** 원문이나 토론을 실제로 읽은 내용만 쓴다. 수치·버전·날짜·인용은 출처에서 확인한 것만 쓴다. 확인 못 한 건 빼거나 "미확인"이라고 표시한다.
- **요약 → 깊은 내용** 순서로 쓴다. 앞부분(TL;DR, Salesforce 요약, Top 5, 써볼 것, 업무 적용)만 읽어도 한 주가 파악되고, 뒷부분(Deep Dive)은 깊게 쓴다.
- **"그래서 나는 뭘 하면 되나"** 섹션이 핵심이다. 써볼 것에는 실제 실행 가능한 명령어나 코드를 넣고, 업무 적용에는 Apex, LWC, Flow, Agentforce, Data Cloud, sf CLI, CI/CD 같은 구체적인 연결점을 넣는다.
- Salesforce에만 갇히지 않는다. AI와 개발 전반의 큰 흐름을 우선하고, Salesforce 관점의 시사점은 따로 붙인다.
- 커뮤니티 반응(HN·Reddit 댓글)은 찬반을 균형 있게 다룬다. 마케팅 문구는 그대로 옮기지 않는다.

## 쉽게 쓰기 (가장 자주 어기는 규칙이니 반드시 지킨다)
독자는 Salesforce 개발 실무자다. AI 연구, 암호학, 인프라 전문가가 아니다. **처음 보는 사람도 한 번 읽고 이해되게** 쓴다.
- 모든 항목은 **"쉽게 말하면"** 한 문장으로 시작한다. 전문용어 없이, 중학생도 알아들을 말로 쓴다.
  - 나쁜 예: "Anthropic이 격자 암호 논문 4편과 Lean 형식 증명을 공개했다. ML-KEM/ML-DSA 파라미터에는 비실용적이다."
  - 좋은 예: "AI가 암호 관련 수학 문제를 새로 풀었다. 하지만 지금 쓰는 암호가 깨진 건 아니라서 당장 할 일은 없다."
- 그다음 **"나랑 무슨 상관?"**을 붙인다. 영향이 있으면 구체적으로, 없으면 "참고만 하면 된다"고 솔직히 쓴다.
- 모든 항목에 **판단 라벨**을 하나 단다. 독자가 "무엇을 해보고 무엇을 넘길지" 스스로 판단하기 어려워하므로 이 라벨이 가장 중요하다.
  - `🟢 지금 해볼 것`: 아래 세 질문 중 둘 이상 "예". (1) 3개월 안에 내 Salesforce 개발 방식이나 학습에 바로 쓸 수 있나? (2) 30분 안에 무료로 해볼 수 있나? (3) 한 주 반짝이 아니라 몇 주째 이어지는 흐름인가?(keywords.json으로 확인)
  - `🟡 알아만 둘 것`: 큰 흐름이라 이름과 뜻은 알아야 하지만 지금 할 일은 없다.
  - `⚪ 넘겨도 됨`: 화제였지만 독자의 업무나 성장과 거리가 멀다. **솔직하게 넘겨도 된다고 말해준다.**
  - 🟢 항목에는 어디서 할 수 있는지 `업무에서 가능`(OpenCode·Agentforce Vibes만으로 가능) 또는 `개인 실습`(Developer Edition org나 개인 PC)을 함께 단다. 독자는 회사에서 OpenCode와 Agentforce Vibes만 쓸 수 있다.
- 이번 주 `⚪ 넘겨도 됨` 항목은 테크 트렌드 끝의 "이번 주 넘겨도 되는 것" 목록에 한 줄씩 모은다.

## 사다리 (최신 뉴스와 독자 사이의 빈 계단)
독자에게는 아직 최적화할 기존 DevOps나 AI 작업 방식이 없다. 그래서 최신 뉴스를 바로 적용하기 어렵다. `config/ladders.json`의 두 사다리(DevOps 7단계, AI 활용 6단계)로 이 간극을 보여준다.
- 사다리와 관련된 항목에는 위치 배지(`<span class="rung">DevOps 7단계</span>`)를 붙인다.
- 독자의 현재 위치(`ladders.json`의 `position`)보다 2단계 이상 위인 뉴스에는 **"이걸 쓰려면"** 한 줄을 붙여 먼저 필요한 칸을 알려준다. 바로 적용이 안 되는 게 정상이라는 점을 분명히 한다.
- "업무 적용"과 "써볼 것"은 독자의 현재 위치에서 한두 칸 위까지만 제안한다. 그보다 위의 것은 🟡로 둔다.
- **🪜 이번 주 한 칸**: 뉴스와 별개로 `practice_path`에서 `data/progress.json`의 `practice` 번호 과제 1개를 다룬다. 같은 주차를 다시 실행하면 `practice_history`에 기록된 번호를 그대로 쓴다.
  - 구성: 과제 → 왜 이 칸이 필요한지(이번 주 뉴스 중 이 칸 위에 있는 것과 연결) → 단계별 방법(명령어는 공식 문서에서 확인한 것만) → 다 했는지 확인하는 방법 → 막히면 볼 공식 문서 링크
  - 다 쓴 뒤 `practice`를 1 증가시키고 `practice_history["<WEEK>"]`에 이번 번호를 기록한다. 독자가 과제를 끝냈는지는 알 수 없으므로, 다음 주 리포트의 한 칸 첫 줄에 "지난주 과제를 아직 못 했다면 그것부터"라고 짧게 적는다.
  - 독자가 `ladders.json`의 `position`을 직접 고치면 그에 맞춰 제안 수준을 바꾼다.
- 전문용어는 **처음 나올 때 괄호로 풀어 쓴다**. 예: "PQC(양자컴퓨터에도 안전한 차세대 암호)", "prompt cache(같은 질문 앞부분을 저장해 비용을 아끼는 기능)". 리포트 끝 **용어 사전**에 이번 주 나온 어려운 용어 5~10개를 모은다.
- 한 문장에는 정보 하나만 담는다. 고유명사, 약어, 수치를 한 문장에 3개 이상 몰아넣지 않는다.
- 문장은 짧게. 한 문단은 3문장 이내.
- 기술 용어는 영어 원어를 그대로 쓰되(예: "MCP 서버") 풀이를 붙인다. 업계 내부 사람만 아는 인물, 사건은 누구인지 한 줄로 소개한다.
- Deep Dive는 깊게 쓰되, 순서를 **쉽게 말하면 → 무슨 일 → 왜 중요 → 커뮤니티 반응 → 나랑 무슨 상관** 으로 고정한다.
- 기초 개념이 나오면 `../guide/map.html#<anchor>`로 링크해 기초 지도로 연결한다.

## 절차

### 1. 준비
```bash
WEEK=$(TZ=Asia/Seoul date +%G-W%V)      # 예: 2026-W49
python3 scripts/collect.py --week "$WEEK"
```
- `data/$WEEK/raw.json`을 읽는다: hackernews(점수순, 상위 25개는 top_comments 포함), reddit, rss, errors.
- `config/profile.md`, `config/sources.json`, `config/delivery.json`, `config/curriculum.json`, `data/progress.json`을 읽는다.
- `docs/guide/my-workflow.html`(독자의 AI 업무 방식 v0)을 훑어본다. "업무 적용"과 "써볼 것"은 이 v0에서 출발하는 다음 한 걸음이어야 한다.
- `data/keywords.json`(지난주까지의 키워드 언급 수 기록)이 있으면 읽는다.

### 2. 보완 수집 (WebSearch / WebFetch)
- **Reddit**: Reddit은 RSS·비인증 접근·신규 API 발급을 모두 막았다(2026-11). 직접 수집하지 말고 (1) raw.json의 HN 글 중 reddit.com 링크, (2) WebSearch로 `site:reddit.com/r/<서브레딧>` + 이번 주 핵심 주제를 검색해 찾은 글만 쓴다. reddit.com 페이지를 WebFetch로 긁거나 우회 수집 서비스는 쓰지 않는다. 찾지 못하면 리포트에 'Reddit 미수집'이라고 적는다.
- **Salesforce 공식**: `sources.json`의 `web_check.pages`를 WebFetch해 지난 7일 안에 나온 글이나 릴리즈 소식을 찾는다. 릴리즈 시즌(Spring/Summer/Winter '2x)이면 비중을 높인다.
- **Salesforce 추가 검색**: WebSearch로 다음을 확인한다. (1) 이번 주 Salesforce 보도자료와 발표, (2) 다가오는 릴리즈 일정(샌드박스 프리뷰, 프로덕션 릴리즈), (3) release update와 지원 종료(retirement, EOL) 공지, (4) `site:reddit.com/r/salesforce` 또는 `r/SalesforceDeveloper` 에서 이번 주 화제가 된 글.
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
  - Deep Dive: AI, Agent, Dev, DevOps, SaaS 카테고리별 2~4개 (총 10~16개). Salesforce 항목은 여기 넣지 않고 Salesforce 카테고리에만 넣는다.
  - ☁️ Salesforce 소식: 5~8개. 아래 하위 분류에 나눠 넣는다(해당 없는 분류는 생략).
    - 📢 릴리즈·공지·지원 종료 / 🤖 Agentforce·AI / 🛠 개발 도구(sf CLI, DX, IDE, 플러그인) / 📰 생태계 뉴스(인수, 파트너, 보안 사고) / 💬 커뮤니티 반응
  - Salesforce 할 일 체크리스트: 이번 주 소식에서 나온 "해야 할 일"과 기한
  - Salesforce 다가오는 일정: 앞으로 8주 안의 날짜(샌드박스 프리뷰, 릴리즈, 지원 종료, 이벤트). 확인된 날짜만 쓴다.
  - 써볼 것: 3개 (도구, 라이브러리, 기능. 무료이거나 무료 체험 가능한 것 우선)
  - 업무 적용: 3개
  - X 화제: 3~6개
- Top 5는 테크 트렌드에서 고른다. Deep Dive에도 포함하고, 그쪽 앵커(`#deep-N`)로 연결한다.
- 용어 사전: 5~10개
- **📚 이번 주 개념**: `data/progress.json`의 `next` 번호에 해당하는 `curriculum.json` 개념 1개. 같은 주차를 다시 실행하는 경우 `history`에 이미 기록된 그 주의 번호를 그대로 쓴다.
  - 구성: 쉽게 말하면 → 비유(가능하면 Salesforce 기능) → 이번 주 뉴스 중 이 개념이 나온 사례 1~2개 → OpenCode나 Agentforce Vibes에서 직접 확인해보는 방법(업무에서 가능한 5분짜리) → 기초 지도 링크
  - 개념 설명도 사실만 쓴다. 도구 기능은 공식 문서에서 확인한 것만 쓴다.
  - 다 쓴 뒤 `data/progress.json`을 `{"next": n+1, "history": {"<WEEK>": n, ...}}`로 갱신한다. 마지막 개념 다음은 1로 돌아가고 제목에 "(심화)"를 붙인다.

### 4. 깊게 읽기
- Top 5와 Deep Dive 항목은 **원문을 WebFetch로 읽고**, HN이나 Reddit 토론이 있으면 상위 댓글도 읽는다(raw.json의 top_comments 활용, 부족하면 토론 페이지를 WebFetch).
- 써볼 것은 공식 문서나 README에서 설치 및 사용 명령을 확인한 뒤 쓴다. 명령어를 지어내지 않는다.
- 업무 적용 코드 예시는 Salesforce에서 실제로 동작하는 문법(Apex, LWC, sf CLI)으로 쓰고, 거버너 리밋과 보안 고려사항을 함께 적는다.

### 5. 웹 리포트 작성
- `templates/report.html`의 구조와 클래스명을 그대로 따라 `docs/reports/$WEEK.html`을 만든다. 템플릿 상단 주석과 `{{...}}`가 남지 않게 한다.
- 같은 주차 리포트가 이미 있으면 조금 고치지 말고 **현재 템플릿 구조로 처음부터 다시 쓴다**. 기존 리포트, selection.json, raw.json은 자료로 참고한다. 특히 기존 리포트에 `part-sf` 섹션이 없으면 옛 형식이므로 반드시 새로 쓴다.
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
  - 속성: `이름`(title), `주차`(text, 예: 2026-W49), `발행일`(date), `키워드`(multi-select, 상위 5개), `웹 리포트`(url), `Top 5`(text), `Salesforce`(text, 이번 주 Salesforce 소식 한 줄 요약들)
  - `Salesforce` 속성이 없는 기존 데이터베이스라면 스키마에 추가한다.
  - `키워드`에 없는 태그가 필요하면 데이터베이스 스키마에 multi-select 옵션을 먼저 추가한 뒤 값을 넣는다.
- 이번 주 페이지를 추가한다. 본문 구성:
  1. 웹 리포트 링크(북마크)
  2. TL;DR(불릿)
  3. 📚 이번 주 개념(제목, 쉽게 말하면, 기초 지도 링크) · 🪜 이번 주 한 칸(과제, 체크박스)
  4. ☁️ Salesforce 소식(하위 분류별 제목과 "쉽게 말하면" 한 줄, 할 일 체크리스트는 Notion 체크박스로, 다가오는 일정)
  5. 🌐 Top 5(각 제목, 판단 라벨, "쉽게 말하면" 한 줄, 원문 링크)
  6. 이번 주 써볼 것(토글 안에 명령어 코드 블록, 업무에서 가능/개인 실습 표시)
  7. 업무 적용 아이디어(토글)
  8. 카테고리별 Deep Dive 제목과 2~3줄 요약(토글, 깊은 본문은 웹 리포트로 연결)
  9. 용어 사전(토글)
  10. "이번 주 실습 기록" 빈 칸: `해본 것:` / `알게 된 것:` / `업무에 쓸 수 있을까?:` (독자가 직접 채운다. 기존 페이지를 갱신할 때 이 칸에 독자가 쓴 내용이 있으면 절대 지우지 않는다)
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
<TL;DR 3줄, 불릿, 쉬운 말로>

📚 이번 주 개념: <개념 제목> — <쉽게 말하면 한 줄>
🪜 이번 주 한 칸: <과제> (<업무에서 가능/개인 실습>)
🟢 이번 주 해볼 것: <항목> (<업무에서 가능/개인 실습>)

☁️ *Salesforce*
• <소식> — <쉽게 말하면 한 줄>
...
✅ 할 일: <할 일 1> (기한), <할 일 2>

🌐 *테크 Top 5*
1. <제목> — <쉽게 말하면 한 줄>
...
🛠 이번 주 써볼 것: <도구1>, <도구2>, <도구3>
🔗 웹 리포트: <URL>   📚 Notion: <Notion 페이지 URL>
```

### 9. 최종 출력
실행 로그 마지막에 다음을 짧게 남긴다: 주차, 수집 건수, 선정 건수, 리포트 URL, Notion URL, Slack 전송 여부, 실패 및 보완 내역.
