# PR #8: 로그인, 회원가입 api 연결

- 저장소: FrontEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-10-12 11:49 KST
- 병합 시각: 2026-10-12 13:24 KST
- 대상 브랜치: `develop`
- 원본: [PR #8](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/8)

**왜**: PR 본문에 따르면 프론트엔드 로그인·회원가입 화면을 백엔드 API와 연결하고, 임시 mockLogin 스위치를 제거하기 위한 작업이다. 공통 요청 함수와 CSRF 헤더 처리로 API 호출 방식을 통일하려는 목적이 드러난다.

**무엇을**: src/api/client.js에 apiRequest·ApiError를, auth.js·member.js에 로그인·로그아웃·내 정보·중복 확인·인증번호·회원가입 호출을 추가했다. Login.jsx, SignUp.jsx, Layout.jsx를 실제 API에 연결하고 mockAuth.js를 삭제했다.

**어떻게**: apiRequest가 credentials 포함 전송, 상태 변경 요청에 X-XSRF-TOKEN 첨부, 실패 응답을 ApiError로 변환한다. Layout은 마운트 시 getMe로 로그인 여부를 확인한다. diff는 일부만 제공되어 vite.config.js, SignUp.jsx 중간 구간 등의 세부 동작은 확인하지 못했다. 실제 서버 연동 결과는 PR 본문 설명에 의존한다.

## 근거

- [youth_guide/src/api/client.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6b3ef702f7c55460079d862983c591bd5d9db2e1/youth_guide/src/api/client.js)
- [youth_guide/src/api/auth.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6b3ef702f7c55460079d862983c591bd5d9db2e1/youth_guide/src/api/auth.js)
- [youth_guide/src/api/member.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6b3ef702f7c55460079d862983c591bd5d9db2e1/youth_guide/src/api/member.js)
- [youth_guide/src/components/Layout.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6b3ef702f7c55460079d862983c591bd5d9db2e1/youth_guide/src/components/Layout.jsx)
- [youth_guide/src/pages/Login.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6b3ef702f7c55460079d862983c591bd5d9db2e1/youth_guide/src/pages/Login.jsx)
- [youth_guide/src/pages/SignUp.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6b3ef702f7c55460079d862983c591bd5d9db2e1/youth_guide/src/pages/SignUp.jsx)
- [youth_guide/src/utils/mockAuth.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6b3ef702f7c55460079d862983c591bd5d9db2e1/youth_guide/src/utils/mockAuth.js)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [feat: firstlogin 라우트 추가](../commits/FE-5c61631b4693c165695c5c54dbc3f67481b9d221.md)
- [Merge branch 'develop' of https://github.com/26-2-CapstoneDesign/FrontEnd into ny](../commits/FE-2d4b93bce6c8011bfb6c3b53874ef5a378a442cc.md)
- [feat: 로그인 api 연결](../commits/FE-d64977c97ef03f90c9d19937335af65cc436e3ac.md)
- [feat: 회원가입 api 연결](../commits/FE-6b3ef702f7c55460079d862983c591bd5d9db2e1.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
