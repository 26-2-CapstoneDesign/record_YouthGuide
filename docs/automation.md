# 작업 기록 자동화

이 저장소의 `analysis/` 폴더는 Obsidian vault로 열 수 있습니다. 상대 경로 Markdown 링크는 Obsidian 그래프와 GitHub 양쪽에서 작동합니다.

## 수집 범위

- `26-2-CapstoneDesign/FrontEnd`의 `develop` 브랜치
- `26-2-CapstoneDesign/BackEnd`의 `develop` 브랜치
- 작성자와 커미터, 원본 시간대와 한국 시간, 커밋 메시지, 변경 파일, 원본 커밋 링크

`analysis/commits`, `analysis/people`, `analysis/timeline`, `analysis/pull-requests`, `analysis/README.md`와 `analysis/work`, `analysis/features`의 `AUTO-` 문서는 자동 생성 파일입니다. 직접 편집하지 마세요. `analysis/work`와 `analysis/features`의 수동 문서는 자동 생성기가 덮어쓰지 않습니다.

개별 커밋의 작성자 표기는 Git의 author 필드를 따릅니다. 팀원 페이지는 동일한 이름을 묶고, [GitHub 계정 연결이 확인된 작성자 별칭](author-identities.md)도 한 페이지에 묶습니다. 공동 작업·리뷰·실제 담당 범위는 커밋만으로 확인할 수 없으므로 작업 문서에 근거와 함께 기록해야 합니다.

메인 목차는 **멤버 → 월별 → 작업별 → 기능별 → PR별** 순서입니다. 멤버와 수동 작성 문서는 제목 기준 ABC 순, 월과 커밋·PR은 오래된 날짜부터 표시합니다. 작업·기능 문서를 추가하면 메인 목차에 제목순으로 자동 연결됩니다.

## 자동 실행

`.github/workflows/analysis-sync.yml`은 15분마다, 수동 실행 시, 이 저장소의 분석 파일이 `main`에 반영될 때 실행됩니다. GitHub 예약 실행은 정확한 시각보다 늦어질 수 있습니다. 워크플로는 두 비공개 저장소를 **읽기 전용 토큰**으로 체크아웃하고 Markdown을 재생성한 뒤, 변경이 있으면 이 저장소에 커밋합니다.

GitHub Actions 저장소 비밀 값:

| 이름 | 용도 |
| --- | --- |
| `SOURCE_REPOS_TOKEN` | FrontEnd·BackEnd 저장소의 Contents: read 및 Pull requests: read 권한을 가진 fine-grained PAT |
| `NOTION_TOKEN` | Notion 연결 토큰. 없으면 Notion 단계만 건너뜀 |
| `ANTHROPIC_API_KEY` | 선택 사항. Claude API로 커밋과 PR diff를 분석하는 키. 설정하면 OpenAI 키보다 우선 사용 |
| `OPENAI_API_KEY` | 선택 사항. Claude 호출에 실패하면 사용할 OpenAI API 키 |

조직 정책상 deploy key가 비활성화되어 있습니다. GitHub의 fine-grained PAT을 만들어 `26-2-CapstoneDesign` 조직의 **FrontEnd와 BackEnd 두 저장소만** 선택하고 `Contents: read` 및 `Pull requests: read` 권한을 부여합니다. 조직의 토큰 승인 정책이 있다면 승인도 완료해야 합니다. 토큰과 Notion 연결 토큰은 GitHub Actions 비밀 값에만 저장하고 파일에는 넣지 않습니다.

`SOURCE_REPOS_TOKEN`이 아직 없으면 워크플로는 경고를 남기고 수집 단계를 건너뜁니다. 비밀 값을 저장한 뒤 다음 예약 실행이나 수동 실행부터 갱신됩니다.

## AI 커밋·PR 분석

Claude Ultra API 크레딧을 쓰려면 [Claude Console API keys](https://platform.claude.com/settings/keys)에서 **크레딧을 연결한 Console 조직**의 API 키를 만듭니다. 키를 이 저장소의 **Settings → Secrets and variables → Actions → New repository secret**에 `ANTHROPIC_API_KEY`로 저장합니다. 키 값은 채팅이나 파일에 넣지 않습니다. 조직에 여러 Workspace가 있다면 키를 사용할 Workspace에 범위를 지정합니다. [Claude Console Billing](https://platform.claude.com/settings/billing)에서 크레딧 잔액을 확인할 수 있습니다.

`ANTHROPIC_API_KEY`를 설정하면 매 실행마다 미분석 커밋 최대 5개와 PR 최대 5개를 Claude Messages API의 `claude-haiku-5-5`로 분석합니다. Claude 호출에 실패하고 `OPENAI_API_KEY`도 있으면 해당 항목을 OpenAI Responses API의 `gpt-6-luna`로 재시도합니다. 실제 사용한 모델명을 결과에 기록합니다. 커밋과 PR 결과는 각각 `analysis/ai-summaries.json`, `analysis/ai-pr-summaries.json`에 저장해 같은 입력에 다시 비용을 쓰지 않습니다. 분석 형식이 바뀌면 이전 요약도 다시 분석합니다. 커밋과 PR 문서에는 **왜·무엇을·어떻게·근거 파일**이 표시됩니다.

기존 기록을 즉시 모두 분석할 때는 GitHub Actions에서 이 워크플로를 수동 실행하며 `backfill_all`을 선택합니다. 다음 예약 실행은 남은 항목부터 이어갑니다.

AI 입력은 커밋의 제목·본문·변경 파일·diff 또는 PR의 제목·본문·변경 파일·diff입니다. `.env`와 키 파일은 제외하고 일반적인 토큰 값은 가리며, 큰 diff는 16,000자까지만 보냅니다. 이 경우 문서에 일부 diff 분석임을 표시합니다. ‘왜’는 동기 근거가 없으면 부족하다고 표시합니다. 실제 담당자·공동 작업·성과를 확정하지 않으므로 외부 포트폴리오에 사용하기 전 원본과 비교해 확인하세요.

## 작업별·기능별 분석

원본 FrontEnd의 `ai_team_docs/docs/worklogs`·`features`와 BackEnd의 `youth-guide-api/docs/worklogs`·`features`에 구조화된 기록이 있으면 `analysis/work/AUTO-*.md` 및 `analysis/features/AUTO-*.md`를 자동 생성합니다. 같은 작업 ID의 기록은 한 페이지로, 같은 기능 ID의 프론트엔드·백엔드 기록은 한 페이지로 묶습니다. 원본 요약·상태·기록 변경 커밋·작성자와 기능 문서의 코드 연결을 표시하고, 작업과 기능을 서로 링크합니다. 이 페이지도 Notion으로 동기화됩니다.

자동 페이지의 상태와 코드 설명은 **원본 문서의 기록**입니다. 기록 문서 변경 커밋 작성자를 실제 기능 구현의 유일한 담당자로 간주하지 않습니다. 원본 기록에 없는 기능이나 실제 실행 검증 결과를 자동으로 만들어 내지 않습니다.

## Notion 연결

대상 상위 페이지: `https://app.notion.com/p/26-2-3db7ea032e9880149835d874bc9fbd48`

1. [Notion 연결 설정](https://www.notion.com/profile/integrations)에서 내부 연결을 만들고 페이지 읽기·삽입·수정 권한을 부여합니다.
2. 대상 상위 페이지에서 그 연결을 추가합니다.
3. 연결 토큰을 이 저장소의 Actions 비밀 값 `NOTION_TOKEN`으로 저장합니다. 토큰을 Markdown이나 채팅에 붙여넣지 않습니다.
4. GitHub Actions의 **Sync project history and Notion** 워크플로를 수동 실행합니다.

Notion에는 팀원·월별 기록·작업·기능·PR 페이지를 미러링하고, 지정한 상위 페이지 맨 위에 같은 순서의 자동 목차를 유지합니다. 개별 커밋 페이지는 Obsidian/GitHub에 두어 Notion을 탐색용으로 유지합니다. Notion 페이지 ID와 내용 해시는 `analysis/.notion-pages.json`에 저장되어 다음 실행 때 같은 페이지를 갱신합니다. 작성자 별칭을 합쳐 더 이상 사용하지 않는 팀원 페이지는 Notion 휴지통으로 옮깁니다. Notion에서 동기화 페이지의 본문을 직접 고치면 다음 실행 때 Markdown 내용으로 교체됩니다. 상위 페이지의 자동 목차 밖 내용은 보존합니다.

Notion 동기화는 [Notion Markdown API v2](https://developers.notion.com/guides/data-apis/working-with-markdown-content)를 사용합니다. API 제한 응답은 `Retry-After`에 따라 재시도합니다.

## 로컬 실행

```sh
python3 -m unittest discover -s tests -v
python3 tools/generate.py --frontend /path/to/FrontEnd --backend /path/to/BackEnd
```

Notion 동기화는 `NOTION_TOKEN`, `NOTION_PARENT_PAGE_ID`, `GITHUB_REPOSITORY`, `GITHUB_REF_NAME` 환경 변수를 설정한 뒤 `python3 tools/notion_sync.py`로 실행할 수 있습니다.
