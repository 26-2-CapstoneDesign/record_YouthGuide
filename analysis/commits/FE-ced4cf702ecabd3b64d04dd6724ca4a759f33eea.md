# REV-xxx-modify-001 : 시험후기 상세 조회수 중복 증가 수정

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [ta4oozlp719](../people/596e11d9245e.md)
- 작성 시각: 2026-11-14 17:44 KST (`2026-11-14T17:44:37+09:00`)
- 커밋 시각: 2026-11-14 17:44 KST (`2026-11-14T17:44:37+09:00`)
- 커미터: ta4oozlp719
- 원본: [커밋 `ced4cf702ecabd3b64d04dd6724ca4a759f33eea`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/ced4cf702ecabd3b64d04dd6724ca4a759f33eea)

## 변경 파일

- `M` [youth_guide/src/pages/review/ReviewDetail.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ced4cf702ecabd3b64d04dd6724ca4a759f33eea/youth_guide/src/pages/review/ReviewDetail.jsx)

**왜**: 시험후기 상세 진입 시 조회수가 중복 증가하는 문제를 수정하기 위한 변경으로 보임. 다만 조회수 중복 증가 원인이 StrictMode 이중 effect 실행인지, 재요청 패턴인지는 diff만으로 확인되지 않음. 댓글 등록·삭제 시 loadReview 재호출을 없애 commentCount를 로컬에서 갱신하는 것도 목적에 포함된 것으로 보임.

**무엇을**: viewedRef로 상세 로드 effect를 한 번만 실행하도록 가드를 추가하고, 댓글 변경 후 loadReview 재호출 대신 commentCount를 delta(+1/-1)만큼 낙관적으로 갱신하도록 refreshAfterCommentChange를 수정함.

**어떻게**: useRef 가드로 마운트 시 loadReview가 한 번만 호출됨. delta가 0이 아니면 setReview로 commentCount를 0 이하로 떨어지지 않게 보정. 삭제 실패(409/404) 시에는 기존대로 delta 없이 목록만 재조회. 단, loadReview 재호출 제거로 조회수 등 서버 집계값이 댓글 변경 후 화면에 반영되지 않을 수 있음. 제공된 diff는 일부 구간만 포함되어 loadReview 정의와 reviewId 변경 시 ref 초기화 여부는 확인 불가.

- 근거 파일: [youth_guide/src/pages/review/ReviewDetail.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ced4cf702ecabd3b64d04dd6724ca4a759f33eea/youth_guide/src/pages/review/ReviewDetail.jsx)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
