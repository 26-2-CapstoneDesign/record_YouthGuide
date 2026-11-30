# PR #6: 홈 화면 구현 (캘린더, 오늘 일정, 추천 자격증)

- 저장소: FrontEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-10-09 05:25 KST
- 병합 시각: 2026-10-09 05:27 KST
- 대상 브랜치: `develop`
- 원본: [PR #6](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/6)

**왜**: 홈 화면에 캘린더·오늘 일정·추천 자격증을 배치하고, 비로그인/로그인 상태에 따라 화면을 나누기 위한 PR. 시험 등록/삭제는 자격증 목록 API 연결 후 진행 예정으로 명시됨.

**무엇을**: Home.jsx에 캘린더(월 이동, 오늘 강조, 주 단위 일정 막대), 오늘 일정 패널, 추천 자격증 카드 6개 구현. MyPage 라우트 추가, 로그인 상태를 Layout으로 올리고 Outlet context로 전달, mockAuth.js 분리.

**어떻게**: Layout이 currentUser를 관리해 Header에 props로 전달하고 Outlet context로 Home에 공급. Home은 비로그인 시 캘린더를 흐림 처리하고 일정은 mock 데이터로 표시. diff가 일부만 제공되어 mockAuth.js 내용과 Home.css 끝부분, Header 나머지 구현은 확인 불가.

## 근거

- [youth_guide/src/pages/Home.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b2fe74608f613a3220136725c39ad09fc1701f99/youth_guide/src/pages/Home.jsx)
- [youth_guide/src/components/Layout.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b2fe74608f613a3220136725c39ad09fc1701f99/youth_guide/src/components/Layout.jsx)
- [youth_guide/src/components/Header.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b2fe74608f613a3220136725c39ad09fc1701f99/youth_guide/src/components/Header.jsx)
- [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b2fe74608f613a3220136725c39ad09fc1701f99/youth_guide/src/App.jsx)
- [youth_guide/src/styles/Home.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b2fe74608f613a3220136725c39ad09fc1701f99/youth_guide/src/styles/Home.css)
- [youth_guide/src/utils/mockAuth.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b2fe74608f613a3220136725c39ad09fc1701f99/youth_guide/src/utils/mockAuth.js)
- [youth_guide/src/pages/MyPage.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b2fe74608f613a3220136725c39ad09fc1701f99/youth_guide/src/pages/MyPage.jsx)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [refactor: 임시 로그인 확인 로직을 mockAuth 유틸로 분리](../commits/FE-e7be0fa02bbf52ef5b6122efb529de141cb6169b.md)
- [refactor: Header의 로그인 상태를 props로 전달 받도록 변경](../commits/FE-f0a968cdca52cc567e59cdd8dd2c2fe98c0a8e2f.md)
- [refactor: 로그인 상태를 Layout에서 관리하고 Outlet context로 공유](../commits/FE-5d6573dd4dd73d6be0d8f109ea1000ff1c8136a3.md)
- [style: 홈 캘린더, 오늘일정, 추천 자격증 스타일 추가](../commits/FE-e3132e3d2e040b3a65f40470c8209d7d3d08134e.md)
- [feat: 홈 페이지 구현(캘린더, 오늘 일정, 추천 자격증)](../commits/FE-0a0b30256e5a3f4f5da8661a76d9128af6d51240.md)
- [feat: 마이페이지 라우트(/mypage) 추가](../commits/FE-b2fe74608f613a3220136725c39ad09fc1701f99.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
