# PR #7: Jb

- 저장소: FrontEnd
- 작성자: [qwerpoiu1020](../people/3ad0ae45eff4.md)
- 생성 시각: 2026-10-10 23:35 KST
- 병합 시각: 2026-10-11 17:15 KST
- 대상 브랜치: `develop`
- 원본: [PR #7](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/7)

**왜**: PR 본문에 따르면 로그인·회원가입 이후 아이디 찾기·비밀번호 찾기·회원가입 완료·아이디/비밀번호 변경 화면을 추가하기 위한 작업이며, 명세에 없는 API는 호출하지 않는다는 방침이다. 관련 이슈는 확인되지 않았다.

**무엇을**: 아이디 찾기(/find-id)·비밀번호 찾기(/find-password)와 각 완료 화면, 회원가입 완료(/signup/complete), 개발 서버 전용 아이디·비밀번호 변경 화면을 추가하고 로그인 버튼 연결과 최초 로그인 자격증·NCS 조회 함수를 더했다. 계약이 없는 API 함수는 null만 반환하도록 구현했다.

**어떻게**: 조회·재설정 함수는 요청 없이 null을 반환해 완료 화면 이동이 일어나지 않는다. 회원가입은 response.ok일 때만 완료 화면으로 이동한다. 아이디 변경의 인증번호 확인은 화면의 123456 비교이며 서버 검증이 아니다. diff는 일부만 제공되어 App.jsx 라우트 등 세부 동작과 실제 응답은 확인하지 못했고, PR 본문도 AuthLayout 이동 후 화면과 일부 변경분을 재실행하지 않았다고 밝힌다.

## 근거

- [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/App.jsx)
- [youth_guide/src/pages/FindId.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/FindId.jsx)
- [youth_guide/src/pages/FindIdComplete.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/FindIdComplete.jsx)
- [youth_guide/src/pages/FindPassword.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/FindPassword.jsx)
- [youth_guide/src/pages/FindPasswordComplete.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/FindPasswordComplete.jsx)
- [youth_guide/src/pages/SignUp.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/SignUp.jsx)
- [youth_guide/src/pages/SignUpComplete.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/SignUpComplete.jsx)
- [youth_guide/src/pages/ChangeId.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/ChangeId.jsx)
- [youth_guide/src/pages/ChangePassword.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/ChangePassword.jsx)
- [youth_guide/src/pages/FirstLogin.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/FirstLogin.jsx)
- [youth_guide/src/pages/Login.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0bfaf51695518709a79f2b950564d2da27a59078/youth_guide/src/pages/Login.jsx)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [feat: add id and password recovery screens without unspecified API calls](../commits/FE-2f3a78601b7698d778341f10d6320902f8f05592.md)
- [Merge remote-tracking branch 'origin/jb' into jb](../commits/FE-e491d8f8f2688194a4119da95799ae5a82e1fd04.md)
- [feat: add signup complete and account change screens](../commits/FE-0bfaf51695518709a79f2b950564d2da27a59078.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
