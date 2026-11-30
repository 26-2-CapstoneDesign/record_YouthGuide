# PR #5: 공통 헤더와 디자인 토큰 추가 및 인증 화면 레이아웃 분리

- 저장소: FrontEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-10-03 21:51 KST
- 병합 시각: 2026-10-03 21:52 KST
- 대상 브랜치: `develop`
- 원본: [PR #5](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/5)

**왜**: 공통 헤더·디자인 토큰 도입과 시안 기준 색상·폰트 통일, 인증 화면 헤더 분리를 목적으로 함. PR 본문에 명시된 목적으로, 시안 기준 통일이 근거.

**무엇을**: tokens.css 추가, index.css를 토큰 기반으로 정리, Header(검색·후기·로그인/프로필 드롭다운·모바일 대응) 구현, AuthLayout 추가 및 /login·/signup 라우트 분리, Layout nav를 Header로 교체. 작성자가 헤더·토큰·라우팅 구조를 구현함.

**어떻게**: Header는 mockLogin 쿼리로 로그인 상태를 토글하고 드롭다운은 외부 클릭·Esc로 닫힘. AuthLayout은 isMinimal 헤더를 사용. 검색 제출과 /mypage 라우트는 미구현 상태. 제공된 diff가 일부(Header.css 잘림)라 나머지 스타일 검증 불가.

## 근거

- [youth_guide/src/components/Header.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/97746b0345d776f90f92cc11dd3de39249d1c6ca/youth_guide/src/components/Header.jsx)
- [youth_guide/src/components/AuthLayout.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/97746b0345d776f90f92cc11dd3de39249d1c6ca/youth_guide/src/components/AuthLayout.jsx)
- [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/97746b0345d776f90f92cc11dd3de39249d1c6ca/youth_guide/src/App.jsx)
- [youth_guide/src/components/Layout.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/97746b0345d776f90f92cc11dd3de39249d1c6ca/youth_guide/src/components/Layout.jsx)
- [youth_guide/src/index.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/97746b0345d776f90f92cc11dd3de39249d1c6ca/youth_guide/src/index.css)
- [youth_guide/src/styles/Header.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/97746b0345d776f90f92cc11dd3de39249d1c6ca/youth_guide/src/styles/Header.css)
- [youth_guide/src/styles/tokens.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/97746b0345d776f90f92cc11dd3de39249d1c6ca/youth_guide/src/styles/tokens.css)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [style: 디자인 캔버스 기준 디자인 토큰 추가](../commits/FE-d7e354e86a816098046e3ee947e6d29f1ebef9d9.md)
- [style: Vite 기본 스타일 제거 및 토큰 기반 전역 스타일 적용](../commits/FE-a98a0d23989b1db88bc058309095a043374b470a.md)
- [chore: Noto Sans KR 폰트 추가 및 lang/타이틀 변경](../commits/FE-a36c3193872a22c6ff965d5dfa77001f1aa56c62.md)
- [style: 헤더 스타일 추가](../commits/FE-2b14a900498ead6f12e18af70caf81285962b071.md)
- [feat: 공통 헤더 컴포넌트 구현 (검색창, 로그인 상태별 메뉴, 프로필 드롭다운)](../commits/FE-d7e730c34b9733e49f6dc8ab40f38274e5040c9e.md)
- [refactor: Layout 임시 nav를 Header로 교체](../commits/FE-f294b317e06c4cf9bee5524be03f5d9ba14b4f4a.md)
- [feat: 로고만 표시하는 인증 화면용 AuthLayout 추가](../commits/FE-d92fdaf57140c640b403ffae2a69ca115a1db6e8.md)
- [refactor: /login, /signup 라우트를 AuthLayout으로 분리](../commits/FE-97746b0345d776f90f92cc11dd3de39249d1c6ca.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
