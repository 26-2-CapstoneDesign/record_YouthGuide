# Merge pull request #10 from 26-2-CapstoneDesign/jb

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [qwerpoiu1020](../people/3ad0ae45eff4.md)
- 작성 시각: 2026-10-15 12:10 KST (`2026-10-15T12:10:21+09:00`)
- 커밋 시각: 2026-10-15 12:10 KST (`2026-10-15T12:10:21+09:00`)
- 커미터: GitHub
- 원본: [커밋 `70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97)

## 변경 파일

- `M` [ai_team_docs/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/CURRENT_STATE.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-acquired-check-001__jb__20261012T011941Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-acquired-check-001__jb__20261012T011941Z.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-acquired-date-001__jb__20261012T160042Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-acquired-date-001__jb__20261012T160042Z.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-api-001__jb__20261012T161154Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-api-001__jb__20261012T161154Z.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-header-001__jb__20261012T153505Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-header-001__jb__20261012T153505Z.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-job-check-001__jb__20261012T155515Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-job-check-001__jb__20261012T155515Z.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-order-001__jb__20261012T155108Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-order-001__jb__20261012T155108Z.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-steps-001__jb__20261012T010431Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-steps-001__jb__20261012T010431Z.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-ui-001__jb__20261012T154513Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-ui-001__jb__20261012T154513Z.md)
- `A` [youth_guide/src/api/onboarding.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/api/onboarding.js)
- `M` [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/App.jsx)
- `M` [youth_guide/src/pages/FirstLogin.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/pages/FirstLogin.jsx)
- `M` [youth_guide/src/styles/FirstLogin.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/styles/FirstLogin.css)

**왜**: 최초 로그인 온보딩 화면의 UI 개선과 미구현 API 연결 준비가 목적으로 드러난다. 커밋·PR 본문에 명시된 문제 정의는 없어 동기 근거 부족에 가깝다. 작업 로그상 취득 자격증 체크 표시, 날짜 팝업 전환, 단계 순서 변경 등이 요청에 따른 수정으로 기록되어 있다.

**무엇을**: FirstLogin.jsx에서 취득 자격증 체크박스 연결, 날짜 팝업 등록, 단계 재배열(4단계)을 구현했고 onboarding.js에 NOT_IMPLEMENTED를 반환하는 조회·저장 함수를 추가했다. CSS와 App.jsx도 함께 수정됐다.

**어떻게**: 선택 상태는 단계 이동 후에도 유지되며 저장 API는 요청을 보내지 않는다. 로그에는 lint 통과와 브라우저 확인, fetch 호출 0건이 기록됐다. diff는 일부만 제공되어 App.jsx 등 세부 변경과 실제 동작은 한계가 있다.

- 근거 파일: [youth_guide/src/pages/FirstLogin.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/pages/FirstLogin.jsx), [youth_guide/src/api/onboarding.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/api/onboarding.js), [youth_guide/src/styles/FirstLogin.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/styles/FirstLogin.css), [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/youth_guide/src/App.jsx), [ai_team_docs/docs/worklogs/firstlogin-api-001__jb__20261012T161154Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-api-001__jb__20261012T161154Z.md), [ai_team_docs/docs/worklogs/firstlogin-acquired-date-001__jb__20261012T160042Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97/ai_team_docs/docs/worklogs/firstlogin-acquired-date-001__jb__20261012T160042Z.md)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
