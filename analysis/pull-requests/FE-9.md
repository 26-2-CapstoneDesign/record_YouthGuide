# PR #9: feat: 시험후기 목록 화면 구현

- 저장소: FrontEnd
- 작성자: [hyelin93](../people/596e11d9245e.md)
- 생성 시각: 2026-10-13 00:01 KST
- 병합 시각: 2026-10-13 19:32 KST
- 대상 브랜치: `develop`
- 원본: [PR #9](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/9)

**왜**: PR 본문에 따르면 백엔드 API 연결 전 화면 확인을 위해 시험후기 목록 화면과 임시 저장소를 구현하는 목적이다. 문제 배경에 대한 구체적 서술은 부족하다.

**무엇을**: 후기 목록 화면(ReviewList.jsx, ReviewList.css)에 검색(자격증명 우선 정렬), 10개 단위 페이지네이션(8개 페이지 번호 묶음), 글쓰기 이동, 빈 결과 안내를 구현했다. reviewStore.js에 localStorage 기반 CRUD·조회수·좋아요 토글과 더미 데이터 생성 함수를 추가했다.

**어떻게**: 검색어는 자격증명 일치 항목을 먼저 배치하고 나머지 제목 일치를 뒤에 둔다. 페이지는 filtered 배열을 slice하여 계산하고 검색 시 1페이지로 초기화한다. 목록 진입 시 location.key 변화로 상태를 리셋한다. 더미 데이터는 100개 미만일 때 모듈 로드 시점에 자동 생성된다. diff에 작성자 기여를 판단할 커밋 이력은 없다.

## 근거

- [youth_guide/src/pages/ReviewList.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/2ad92602fb5f0bc9779b15b87bf61565c1c2af4a/youth_guide/src/pages/ReviewList.jsx)
- [youth_guide/src/styles/ReviewList.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/2ad92602fb5f0bc9779b15b87bf61565c1c2af4a/youth_guide/src/styles/ReviewList.css)
- [youth_guide/src/utils/reviewStore.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/2ad92602fb5f0bc9779b15b87bf61565c1c2af4a/youth_guide/src/utils/reviewStore.js)

## 연결된 커밋

- [feat: 시험후기 목록 화면 구현](../commits/FE-2ad92602fb5f0bc9779b15b87bf61565c1c2af4a.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
