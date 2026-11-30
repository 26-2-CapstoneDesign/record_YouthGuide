# feat: add first login certificate onboarding page

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [KimJungbin](../people/3ad0ae45eff4.md)
- 작성 시각: 2026-10-02 20:39 KST (`2026-10-02T20:39:21+09:00`)
- 커밋 시각: 2026-10-02 20:39 KST (`2026-10-02T20:39:21+09:00`)
- 커미터: KimJungbin
- 원본: [커밋 `e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e)

## 변경 파일

- `M` [ai_team_docs/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/ai_team_docs/docs/CURRENT_STATE.md)
- `A` [ai_team_docs/docs/worklogs/firstlogin-001__jb__20261002T110244Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/ai_team_docs/docs/worklogs/firstlogin-001__jb__20261002T110244Z.md)
- `M` [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/youth_guide/src/App.jsx)
- `A` [youth_guide/src/pages/FirstLogin.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/youth_guide/src/pages/FirstLogin.jsx)
- `A` [youth_guide/src/styles/FirstLogin.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/youth_guide/src/styles/FirstLogin.css)

**왜**: 동기 근거 부족: 커밋 제목은 최초 로그인 관심 자격증 선택 페이지 추가를 말하지만, 로그인 후 온보딩 진입이나 해결하려는 문제를 명시한 근거는 본문에 없다. 워크로그는 백엔드 구축 전 UI 시안 구현 목적을 밝힌다.

**무엇을**: FirstLogin.jsx·FirstLogin.css 신규 추가와 App.jsx에 개발 서버 전용 임시 라우트 등록. mock 자격증 목록에서 관심 추가·취소, 페이지네이션, 검색·분류 필터, 완료 안내를 구현. 로그인·회원가입 파일은 수정하지 않음.

**어떻게**: 화면 상태와 mock 배열만 사용하고 API 호출은 없다. 워크로그에 lint·build 통과와 브라우저 동작 확인이 기록되어 있다. 다만 제공된 diff는 일부(partial)이고 FirstLogin.jsx 등 파일 본문이 잘려 있어 세부 구현은 확인하지 못했다.

- 근거 파일: [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/youth_guide/src/App.jsx), [youth_guide/src/pages/FirstLogin.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/youth_guide/src/pages/FirstLogin.jsx), [youth_guide/src/styles/FirstLogin.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/youth_guide/src/styles/FirstLogin.css), [ai_team_docs/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/ai_team_docs/docs/CURRENT_STATE.md), [ai_team_docs/docs/worklogs/firstlogin-001__jb__20261002T110244Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e/ai_team_docs/docs/worklogs/firstlogin-001__jb__20261002T110244Z.md)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
