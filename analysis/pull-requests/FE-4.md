# PR #4: 로그인·회원가입 API 요청 및 최초 로그인 자격증 온보딩 UI

- 저장소: FrontEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-10-01 16:50 KST
- 병합 시각: 2026-10-10 22:36 KST
- 대상 브랜치: `develop`
- 원본: [PR #4](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/4)

**왜**: 로그인 API 연동(AUTH-01 제안값)과 회원가입 UI·검증, 최초 로그인 자격증 mock 페이지 추가 목적이 PR 본문에 명시됨. 백엔드 미구축으로 실서버 검증 근거는 없음.

**무엇을**: Login.jsx에 AUTH-01 POST 요청·빈 값 검사·상태별 문구, SignUp.jsx에 MEM-01 요청과 입력 검증, FirstLogin.jsx에 관심·취득 자격증 mock UI가 추가됨. 토큰·세션 저장은 없음.

**어떻게**: fetch 상대 경로로 {loginName,password} 전송 후 HTTP 상태별 문구 분기. 백엔드 응답은 미확인(404 확인만 기재). FirstLogin은 서버 호출 없이 화면 상태만 관리. diff 일부만 제공되어 SignUp·FirstLogin 세부 로직은 한계가 있음.

## 근거

- [youth_guide/src/pages/Login.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/566fdabef5dba959446ec23f3a31a6242d5f85fe/youth_guide/src/pages/Login.jsx)
- [youth_guide/src/pages/SignUp.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/566fdabef5dba959446ec23f3a31a6242d5f85fe/youth_guide/src/pages/SignUp.jsx)
- [youth_guide/src/pages/FirstLogin.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/566fdabef5dba959446ec23f3a31a6242d5f85fe/youth_guide/src/pages/FirstLogin.jsx)
- [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/566fdabef5dba959446ec23f3a31a6242d5f85fe/youth_guide/src/App.jsx)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [feat: implement signup UI and link from login](../commits/FE-ff75c557a4c0c7f8c8de574ad819e654b00bb124.md)
- [docs: update signup integration status](../commits/FE-b8a6a966a84cbebc431ddcd477ff41e4dfe5d012.md)
- [feat: add login and signup API requests](../commits/FE-cbfaa92d2580c241199e8f7c0026439bb6a6299d.md)
- [docs: sync login and signup integration status to PR_REVIEW](../commits/FE-5af6b8972b77d3db2ab863b2e14ed5975d1d3ded.md)
- [feat: add first login certificate onboarding page](../commits/FE-e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e.md)
- [docs: rename first login task id to firstlogin-001](../commits/FE-5dcb48303aa817a546ff7a7f82ad617bb35b77ae.md)
- [feat: hide signup password hint when requirements are met](../commits/FE-8e139b480b6c72b00e43a4fdb72f9f2be73fb682.md)
- [Merge branch 'develop' into jb](../commits/FE-566fdabef5dba959446ec23f3a31a6242d5f85fe.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
