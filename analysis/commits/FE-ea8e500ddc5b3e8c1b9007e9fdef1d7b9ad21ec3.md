# Merge pull request #26 from 26-2-CapstoneDesign/ny

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-09 03:54 KST (`2026-11-09T03:54:27+09:00`)
- 커밋 시각: 2026-11-09 03:54 KST (`2026-11-09T03:54:27+09:00`)
- 커미터: GitHub
- 원본: [커밋 `ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3)

## 변경 파일

- `A` [youth_guide/src/api/certificates.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3/youth_guide/src/api/certificates.js)
- `M` [youth_guide/src/pages/certification/CertificationDetail.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3/youth_guide/src/pages/certification/CertificationDetail.jsx)
- `M` [youth_guide/src/pages/certification/CertificationList.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3/youth_guide/src/pages/certification/CertificationList.jsx)

**왜**: PR 본문이 없어 동기 근거 부족. 다만 diff상 자격증 목록·상세 화면을 목 데이터에서 서버 API(CERT-01, CERT-02, INT-01~03)로 전환하려는 목적이 드러남.

**무엇을**: 새 API 모듈 certificates.js 추가(목록·상세·관심 등록/해제, 일정 가공 함수). CertificationDetail은 서버 ID일 때 실제 회차 일정과 관심 등록을 연결하고, CertificationList는 서버 페이지네이션 목록에 상세 일정을 붙여 표시하도록 변경.

**어떻게**: 목록 로드 시 보이는 항목마다 상세를 병렬 호출해 일정을 채우고, 서버 ID가 아니면 기존 목 상세를 유지하는 분기 구조. diff가 일부만 제공되어 apiRequest 구현, 라우팅, 스타일 파일의 실제 동작은 확인 불가.

- 근거 파일: [youth_guide/src/api/certificates.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3/youth_guide/src/api/certificates.js), [youth_guide/src/pages/certification/CertificationDetail.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3/youth_guide/src/pages/certification/CertificationDetail.jsx), [youth_guide/src/pages/certification/CertificationList.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea8e500ddc5b3e8c1b9007e9fdef1d7b9ad21ec3/youth_guide/src/pages/certification/CertificationList.jsx)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
