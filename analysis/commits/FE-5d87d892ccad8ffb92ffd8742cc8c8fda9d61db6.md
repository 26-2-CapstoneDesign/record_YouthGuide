# style: 마이페이지 스크롤 등장 효과와 연한 테두리 적용

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-09 06:40 KST (`2026-11-08T21:40:21Z`)
- 커밋 시각: 2026-11-09 06:40 KST (`2026-11-08T21:40:21Z`)
- 커미터: eoyan
- 원본: [커밋 `5d87d892ccad8ffb92ffd8742cc8c8fda9d61db6`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/5d87d892ccad8ffb92ffd8742cc8c8fda9d61db6)

## 변경 파일

- `M` [youth_guide/src/styles/MyPage.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/5d87d892ccad8ffb92ffd8742cc8c8fda9d61db6/youth_guide/src/styles/MyPage.css)

**왜**: PR 본문·커밋 메시지에 명시된 동기 근거 부족. 다만 스크롤 등장 효과(reveal)와 연한 테두리 색 변경을 목적으로 한 스타일 변경으로 보인다.

**무엇을**: MyPage.css에서 --mypage-border를 #eef4ff로 변경하고, .mypage .reveal 및 .is-visible에 스크롤 시 아래에서 떠오르는 opacity·transform 트랜지션을 추가했다. 숫자 카드(mypage-stats)에는 0.25s 지연을 주었다.

**어떻게**: utils/scrollReveal.js가 붙이는 reveal·is-visible 클래스에 반응한다. prefers-reduced-motion 환경에서는 애니메이션을 끄고 즉시 표시한다. 다른 파일의 실제 적용 여부와 scrollReveal.js 동작은 diff에 없어 확인하지 못했다.

- 근거 파일: [youth_guide/src/styles/MyPage.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/5d87d892ccad8ffb92ffd8742cc8c8fda9d61db6/youth_guide/src/styles/MyPage.css)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
