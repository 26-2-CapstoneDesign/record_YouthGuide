# feat : 관리자 1:1 문의 API 호출·라벨·오류 정책 추가 (WBS 13.07)

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-15 12:19 KST (`2026-11-15T12:19:59+09:00`)
- 커밋 시각: 2026-11-15 12:19 KST (`2026-11-15T12:19:59+09:00`)
- 커미터: upbit123
- 원본: [커밋 `bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc)

## 변경 파일

- `M` [youth_guide/src/pages/admin/api.test.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc/youth_guide/src/pages/admin/api.test.js)
- `M` [youth_guide/src/pages/admin/api/index.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc/youth_guide/src/pages/admin/api/index.js)
- `M` [youth_guide/src/pages/admin/labels.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc/youth_guide/src/pages/admin/labels.js)

**왜**: 1:1 문의 관리자 답변 기능 구현 목적(WBS 13.07)이 커밋 제목과 맥락에 명시됨. 문의 답변 쓰기는 reason 없이 보내야 해서 writeRaw 분리, 답변 입력 검사와 오류 처리 정책 필요.

**무엇을**: api/index.js에 inquiries.list·detail·answer와 reason 없는 writeRaw 추가. labels.js에 문의 상태·유형·답변 액션·대상 라벨, INQUIRY 오류 코드 refresh/missing 정책, inquiryAnswerError와 2000자 상수 추가. api.test.js에 경로·본문 정리·입력 검사·라벨 테스트 추가.

**어떻게**: answer는 answerBody를 trim해 expectedVersion과 함께 POST하고 reason은 보내지 않음. inquiryAnswerError는 공백만 거부하고 정리 후 2000자 초과를 막음. 실제 서버 응답·화면 연결은 diff에 없어 확인 불가.

- 근거 파일: [youth_guide/src/pages/admin/api/index.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc/youth_guide/src/pages/admin/api/index.js), [youth_guide/src/pages/admin/labels.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc/youth_guide/src/pages/admin/labels.js), [youth_guide/src/pages/admin/api.test.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/bf520de9a09a376f5b7aef0a2cf1baeb78bd44cc/youth_guide/src/pages/admin/api.test.js)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
