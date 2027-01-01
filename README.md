<div align="center">
  <img src="public/ondo.svg" width="144" alt="ondo">
  <h1>온도 · 채용 데이터 분석 플랫폼</h1>
  <p>산업과 경력별로 공고를 비교하고, 차트에 분석 조건을 담아 공유합니다.</p>
  <p><strong>SSAFY 16기 · PJT 11 개인 확장</strong></p>

[화면](#화면) · [구현](#구현) · [데이터 해석](#데이터-해석) · [실행 방법](#실행-방법) · [검증 범위](#검증-범위)
</div>

![온도 홈의 산업별 채용 현황과 연봉 분포](docs/dashboard.jpg)

## 화면

**요구 경력 3년 이하**를 선택하면 전체 10,000건에서 2,599건으로 좁혀집니다. 이 조건에서 연봉 중앙값은 7,148만원이고, IT 공고는 431건입니다. 두 차트와 요약 지표가 같은 공고 집합을 사용합니다.

![경력 3년 이하 공고의 산업별 건수와 연봉 분포](docs/insights.jpg)

| 홈 | 공고 탐색 | 상세 비교 |
| :---: | :---: | :---: |
| <img src="docs/mobile.jpg" width="248" alt="모바일 홈"> | <img src="docs/jobs.jpg" width="248" alt="공고 목록과 정렬"> | <img src="docs/detail.jpg" width="248" alt="공고와 산업 중앙값 비교"> |
| 산업별 현황 | 검색·관심 등록 | 연봉 비교·글쓰기 |

## 구현

| 영역 | 기술과 구현 내용 |
| --- | --- |
| 데이터 API | [FastAPI · Pandas](server.py)로 서버 시작 시 JSONL을 정제하고 산업별 연봉 중앙값을 계산합니다. |
| 탐색 | [Vue 3 · Pinia · Axios](src/jobs.js)로 처음에 공고를 한 번 받아 검색·필터·관심 목록을 공유합니다. 목록은 12건씩 표시합니다. |
| 시각화 | [Chart.js](src/Bars.vue)의 가로 막대로 산업명을 읽기 쉽게 배치하고 [ECharts](src/Distribution.vue)의 툴팁으로 연봉 구간별 건수를 보여줍니다. 차트마다 최댓값 하나만 강조합니다. |
| 기록 | [게시글과 댓글](src/Posts.vue)은 SQLAlchemy로 저장합니다. 관심 공고는 브라우저에, 작성 중인 글은 탭별로 보관합니다. |

**차트를 공유하는 방법**
대시보드에서 필터를 설정하고 차트 위 클립을 누릅니다. 관련 공고를 선택한 뒤 글을 등록하면 차트 PNG와 선택 조건이 함께 저장됩니다. 다른 필터로 바꿔도 게시글에는 작성 당시의 차트가 남습니다.

## 데이터 해석

화면과 수치는 SSAFY 교육용 자료 기준입니다. 실제 채용 시장을 대표하지 않습니다.

- **분류와 식별**　16개 산업을 기준으로 비교합니다. 기업명·직무명·산업·연봉·요구 경력·지원자 수를 조합해 ID를 만듭니다.
- **전처리**　공백을 정리하고 중복, 깨진 레코드, 필수값 누락, 0원 이하 연봉, 음수 경력·지원자 수를 제외합니다. 원본 10,000건은 모두 유효했습니다.
- **분포**　공고 날짜가 없어 시계열 대신 1,000만원 간격으로 연봉을 집계했습니다. 9,000만원 이상 1억원 미만이 1,632건으로 가장 많았습니다.
- **비교 기준**　상세 화면은 현재 공고와 해당 산업 전체의 중앙값을 비교합니다. 모집 인원이 없어 지원자 수를 경쟁률로 해석하지 않습니다.

## 실행 방법

Python 3.12와 Node.js 24를 사용합니다. 아래 명령은 프로젝트 루트에서 Windows PowerShell 기준으로 실행합니다.

### 1. 데이터 선택

원본이 있다면 상위 폴더의 `dataset/jobs_careers/jobs_careers.jsonl`을 자동으로 읽습니다. 다른 위치는 `.env`의 `JOBS_FILE`에 절대 경로를 지정하세요.

**원본 없이 체험하기**　아래 명령으로 가상 기업 1,000건을 생성합니다. 두 번째 줄은 현재 PowerShell 세션에서만 적용됩니다. 예시 수치는 위 화면과 다릅니다.

```powershell
python make_demo.py
$env:JOBS_FILE = (Resolve-Path .\demo.jsonl).Path
```

### 2. 설치와 실행

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npx --yes pnpm@11.25.0 install --frozen-lockfile --ignore-scripts
npx --yes pnpm@11.25.0 run build
.\.venv\Scripts\python.exe -m uvicorn server:app --host 127.0.0.1 --port 8111
```

[홈](http://127.0.0.1:8111/) · [대시보드](http://127.0.0.1:8111/#/insights) · [API 명세](http://127.0.0.1:8111/api/docs)

프론트엔드 개발 시 별도 터미널에서 `npx pnpm@11.25.0 run dev`를 실행합니다. Vite가 API 요청을 8111 포트로 전달합니다.

<details>
<summary>선택 설정 · AI 분석 및 글 교정</summary>

기본 기능에는 키가 필요 없습니다. [.env.example](.env.example)을 참고해 `.env`에 `AI_ENABLED=true`와 `AI_PROVIDER=openai` 또는 `gemini`를 지정하고 해당 키만 채운 뒤 서버를 재시작합니다. 모델은 `AI_MODEL`에서 변경할 수 있습니다.

분석은 집계값을, 교정은 글 본문을 외부에 전송합니다. 버튼을 누르면 비용이 발생할 수 있습니다. 교정 결과는 변경 전후를 비교해 선택적으로 적용합니다. 민감한 정보는 입력하지 마세요.
</details>

<details>
<summary>선택 설정 · PostgreSQL과 Docker Compose</summary>

기본 DB는 SQLite입니다. PostgreSQL은 `DATABASE_URL`에 SQLAlchemy psycopg 주소를 지정합니다. [Docker Compose](compose.yaml)는 위 원본 데이터 경로가 필요합니다. `.env`에 영숫자로 된 `POSTGRES_PASSWORD`를 설정하고 8111 포트를 비운 뒤 `docker compose up --build`를 실행합니다. 기존 SQLite 데이터는 자동 이관되지 않습니다.
</details>

## 검증 범위

- `.\.venv\Scripts\python.exe -m unittest -v`로 [API 테스트 5개](test_server.py)를 실행합니다. 원본은 10,000건·16개 산업, 예시는 1,000건·8개 산업을 기준으로 검증합니다.
- 브라우저에서 검색, 필터, 차트 첨부, 글·댓글 저장, 관심 등록과 반응형 메뉴를 확인했습니다.
- AI는 모의 응답으로 검증했습니다. 실제 모델 호출과 Docker·PostgreSQL 실행은 확인하지 않았습니다.
- 개인 학습용 로컬 앱입니다. 계정 인증, 외부 채용 API 보강, 원 과제의 팀 GitLab 제출은 포함하지 않았습니다. 외부 공개 전 인증과 요청 제한, 데이터 이용 권한을 확인해야 합니다.
