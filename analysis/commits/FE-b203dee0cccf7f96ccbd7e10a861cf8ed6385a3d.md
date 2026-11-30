# feat: add admin member API adapter and restriction error policies

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-07 23:56 KST (`2026-11-07T23:56:46+09:00`)
- 커밋 시각: 2026-11-07 23:56 KST (`2026-11-07T23:56:46+09:00`)
- 커미터: upbit123
- 원본: [커밋 `b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d)

## 변경 파일

- `M` [youth_guide/src/pages/admin/api.test.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/api.test.js)
- `M` [youth_guide/src/pages/admin/api/index.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/api/index.js)
- `M` [youth_guide/src/pages/admin/labels.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/labels.js)
- `M` [youth_guide/src/pages/admin/live/ReportDetailPage.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/live/ReportDetailPage.jsx)

**왜**: 회원 관리 API 연동 및 응답 불명확 쓰기 오류 정책 필요성이 PR 본문과 코드(unknown 정책, 자동 재전송 금지)에서 드러난다. 다만 어떤 운영 사고가 있었는지에 대한 구체적 근거는 부족하다.

**무엇을**: 회원 목록·상세·신고·제한 조회와 작성 제한·해제 명령 어댑터를 추가하고, 오류 정책에 제한 관련 코드와 unknown(응답 없음·5xx) 분기를 도입했다. 신고 처리 화면은 unknown 시 재제출 전 확인을 안내한다.

**어떻게**: errorPolicy가 status 0·5xx를 unknown으로 분류해 자동 재전송을 막고, ReportDetailPage가 이를 받아 refresh 후 안내 메시지를 띄운다. 제한 명령은 expectedVersion 없이 숫자 기간을 보낸다. 회원 화면 컴포넌트는 diff에 없어 실제 소비 여부는 확인되지 않는다.

- 근거 파일: [youth_guide/src/pages/admin/api/index.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/api/index.js), [youth_guide/src/pages/admin/labels.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/labels.js), [youth_guide/src/pages/admin/live/ReportDetailPage.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/live/ReportDetailPage.jsx), [youth_guide/src/pages/admin/api.test.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b203dee0cccf7f96ccbd7e10a861cf8ed6385a3d/youth_guide/src/pages/admin/api.test.js)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
