# PR #3: feat: 로그인 UI 구현

- 저장소: FrontEnd
- 작성자: [qwerpoiu1020](../people/3ad0ae45eff4.md)
- 생성 시각: 2026-09-30 23:05 KST
- 병합 시각: 2026-09-30 23:08 KST
- 대상 브랜치: `develop`
- 원본: [PR #3](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/3)

**왜**: 로그인 화면 UI를 기존 디자인에 맞춰 구현하기 위한 작업이며, 백엔드 API가 아직 연결되지 않아 실제 인증 처리는 제외한다고 PR 본문에 명시되어 있다. 동기는 근거 있음.

**무엇을**: 로그인 페이지 UI(아이디·비밀번호 입력, 비밀번호 최대 20자 제한, 로그인 상태 유지 체크박스, 로그인 버튼 클릭 시 서버 미연결 안내 메시지, 아이디/비밀번호 찾기 버튼)를 Login.jsx에 구현하고 스타일을 styles/Login.css로 분리했다. 회원가입 버튼은 Login.jsx에 있으나 PR 본문과 LOGIN.md의 범위 설명은 다르다.

**어떻게**: Login.jsx는 useState로 입력 상태를 관리하고 maxLength={20}을 적용하며, handleSubmit은 API 호출 없이 안내 문구만 설정한다. 브라우저 상호작용과 API 연동은 확인되지 않았고 diff가 일부만 제공되어 전체 영향은 확인할 수 없다.

## 근거

- [youth_guide/src/pages/Login.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b5e423a0787352a0a93edddc5606b117664ec44b/youth_guide/src/pages/Login.jsx)
- [youth_guide/src/styles/Login.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b5e423a0787352a0a93edddc5606b117664ec44b/youth_guide/src/styles/Login.css)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [feat: implement login UI](../commits/FE-b5e423a0787352a0a93edddc5606b117664ec44b.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
