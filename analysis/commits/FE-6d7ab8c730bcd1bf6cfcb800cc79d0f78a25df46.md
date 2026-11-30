# Merge pull request #31 from 26-2-CapstoneDesign/icon-profile

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-11 00:11 KST (`2026-11-11T00:11:19+09:00`)
- 커밋 시각: 2026-11-11 00:11 KST (`2026-11-11T00:11:19+09:00`)
- 커미터: GitHub
- 원본: [커밋 `6d7ab8c730bcd1bf6cfcb800cc79d0f78a25df46`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/6d7ab8c730bcd1bf6cfcb800cc79d0f78a25df46)

## 변경 파일

- `M` [youth_guide/src/pages/review/ReviewDetail.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6d7ab8c730bcd1bf6cfcb800cc79d0f78a25df46/youth_guide/src/pages/review/ReviewDetail.jsx)

**왜**: 동기 근거 부족. PR 제목과 컨텍스트상 시험 후기 상세의 작성자·댓글 아바타를 이니셜 대신 마스코트 프로필로 바꾸려는 목적으로 보이나, 명시된 문제 기술은 없음.

**무엇을**: ReviewDetail.jsx에서 ProfileAvatar 컴포넌트를 import하고, 댓글 아바타(size 24)와 후기 작성자 아바타(size 28)를 기존 이니셜 div 대신 authorId 우선(없으면 author) 키로 렌더링하도록 변경.

**어떻게**: 기존 author 첫 글자 표시를 profileKey 기반 ProfileAvatar로 교체. authorId가 없으면 author 문자열을 키로 사용하는 폴백 구조. ProfileAvatar 내부 구현은 diff에 없어 확인 불가.

- 근거 파일: [youth_guide/src/pages/review/ReviewDetail.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6d7ab8c730bcd1bf6cfcb800cc79d0f78a25df46/youth_guide/src/pages/review/ReviewDetail.jsx)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
