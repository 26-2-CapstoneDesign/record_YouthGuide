# feat: 마이페이지에 스크롤 등장 효과 연결

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-09 06:40 KST (`2026-11-08T21:40:21Z`)
- 커밋 시각: 2026-11-09 06:40 KST (`2026-11-08T21:40:21Z`)
- 커미터: eoyan
- 원본: [커밋 `6560c08e45d407af07eae6ff7bdd7abee147faa3`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/6560c08e45d407af07eae6ff7bdd7abee147faa3)

## 변경 파일

- `M` [youth_guide/src/pages/mypage/MyPage.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6560c08e45d407af07eae6ff7bdd7abee147faa3/youth_guide/src/pages/mypage/MyPage.jsx)

**왜**: 마이페이지에도 홈과 같은 스크롤 등장 효과를 적용해 화면 일관성을 맞추려는 목적으로 보인다. 다만 PR 본문이 없어 구체적 요구 근거는 부족하다.

**무엇을**: MyPage.jsx에 setupScrollReveal 유틸을 import하고, 페이지 루트 div에 ref를 달아 환영 텍스트·통계·섹션 요소를 스크롤 등장 대상으로 지정했다.

**어떻게**: 마운트 시 setupScrollReveal을 한 번 호출하며 정리(cleanup) 반환값이 effect로 전달된다. 유틸 구현과 CSS 클래스 연결은 diff에 없어 실제 동작은 확인 불가하다. 대상 셀렉터가 실제 렌더링 요소와 맞는지도 확인되지 않는다.

- 근거 파일: [youth_guide/src/pages/mypage/MyPage.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6560c08e45d407af07eae6ff7bdd7abee147faa3/youth_guide/src/pages/mypage/MyPage.jsx)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
