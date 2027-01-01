# Jobscope · 잡스코프

SSAFY 11회차 개인 확장 프로젝트. 16개 산업의 채용 공고 10,000건을 검색하고, 같은 조건에서 연봉 분포를 비교해 차트와 의견을 공유합니다. 교육용 데이터로 현재 채용 시장을 추정할 수 없습니다.

![잡스코프 채용 대시보드](docs/dashboard.jpg)

## 로컬 실행

Python 3.12, Node 24, pnpm 11 환경에서 Jobscope 폴더를 기준으로 실행합니다. 원본 데이터는 저장소에 포함하지 않습니다. 상위 폴더의 `dataset/jobs_careers/jobs_careers.jsonl`을 읽으며 다른 위치는 `.env`의 JOBS_FILE에 지정합니다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
npx --yes pnpm@11.25.0 install --frozen-lockfile --ignore-scripts
npx --yes pnpm@11.25.0 run build
.\.venv\Scripts\python.exe -m uvicorn server:app --host 127.0.0.1 --port 8111
```

[홈](http://127.0.0.1:8111/) · [API 명세](http://127.0.0.1:8111/api/docs)

프론트엔드 개발은 별도 터미널에서 `npx pnpm@11.25.0 run dev`를 실행합니다. Vue Router 해시 경로를 사용하며 API는 8111 포트로 전달합니다. 테스트는 `.\.venv\Scripts\python.exe -m unittest`로 실행합니다.

## 구현

- Vue 3, Pinia, Axios로 최초 1회 공고를 읽고 검색, 관심 공고, 산업, 요구 경력 상한 조건을 결합합니다. 목록은 페이지당 12개를 표시합니다.
- FastAPI와 Pandas로 파일을 읽고 산업별 중앙값을 계산합니다. 관심 공고는 현재 브라우저에, 게시글·댓글과 첨부 차트는 SQLite에 저장합니다. 글쓰기 도중 대시보드로 이동하면 같은 탭에서 해당 공고의 초안을 복원합니다.
- 대시보드의 클립을 누르고 공고를 선택해 글을 쓰면 필터 설명과 차트 PNG가 첨부됩니다. 다운로드 버튼으로 PNG를 따로 저장할 수도 있습니다.

## 데이터와 시각화

기업명·직무명·산업·연봉·경력·지원자 수를 조합해 식별자를 부여했습니다. 산업을 분류 기준으로 사용하고 최소 경력은 연 단위 수치로 다룹니다. 공고 날짜가 없어 시간 추세 대신 분포를 표시합니다. 모집 인원이 없어 지원자 수를 경쟁률로 해석하지 않습니다.

형식이 깨진 줄, 필수값 누락, 0원 이하 연봉, 음수 경력·지원자 수는 제외합니다. 불필요한 공백을 정리하고 동일 레코드를 중복 제거합니다. 원본 10,000건 모두 유효했습니다. 고연봉 자체를 오류로 단정하지 않고 극단값에 덜 민감한 중앙값을 대표 지표로 사용했습니다.

| 차트 | 구현과 해석 |
| --- | --- |
| 산업별 공고 수 | Chart.js 가로 막대로 긴 산업명을 읽기 쉽게 배치합니다. 전체에서 IT가 1,715건으로 가장 많습니다. |
| 연봉 분포 | ECharts로 구간별 건수와 툴팁을 표시합니다. 구간은 하한 포함, 상한 제외입니다. 9천만원 이상 1억원 미만이 1,632건으로 가장 많습니다. |
| 상세 비교 | 공고 연봉과 해당 산업 전체의 중앙값을 같은 축에서 비교합니다. |

## 선택 기능

기본값은 AI 비활성입니다. `.env.example`을 `.env`로 복사한 뒤 AI_ENABLED=true, AI_PROVIDER=openai 또는 gemini와 해당 키를 설정하고 서버를 재시작합니다. AI_MODEL로 호환 모델을 지정할 수 있습니다. 분석 버튼은 집계값, 교정 버튼은 게시글 본문을 외부에 전송하고 비용이 발생할 수 있습니다. 본문에 민감한 정보를 넣지 마세요. diff로 수정 전후를 확인한 뒤 적용합니다.

PostgreSQL은 DATABASE_URL에 SQLAlchemy psycopg 주소를 지정합니다. Docker Compose는 .env에 POSTGRES_PASSWORD를 영숫자로 설정한 뒤 로컬 서버를 끄고 `docker compose up --build`로 시작합니다. 기존 SQLite 데이터는 자동 이관되지 않습니다.

로컬 학습용으로 계정 인증 없이 동작합니다. 외부 공개 전 인증, 요청 제한, 자료 배포 권한 확인이 필요합니다. 원 과제의 팀 GitLab 제출, 외부 채용 정보 API 보강은 포함하지 않았습니다.

[모바일 화면](docs/mobile.jpg)
