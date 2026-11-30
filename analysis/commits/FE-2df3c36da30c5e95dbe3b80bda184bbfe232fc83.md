# feat: 가입 직후 첫 로그인 판단용 온보딩 표시 유틸 추가

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-01 07:13 KST (`2026-11-01T07:13:49+09:00`)
- 커밋 시각: 2026-11-01 07:13 KST (`2026-11-01T07:13:49+09:00`)
- 커미터: eoyan
- 원본: [커밋 `2df3c36da30c5e95dbe3b80bda184bbfe232fc83`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/2df3c36da30c5e95dbe3b80bda184bbfe232fc83)

## 변경 파일

- `A` [youth_guide/src/utils/onboardingFlag.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/2df3c36da30c5e95dbe3b80bda184bbfe232fc83/youth_guide/src/utils/onboardingFlag.js)

**왜**: 가입 직후 첫 로그인 때만 최초 로그인 화면(/firstlogin)으로 보내기 위한 목적이 커밋 메시지와 파일 주석에 명시됨. 서버 온보딩 상태 부재(WBS GAP-05 미정)로 브라우저 로컬 저장을 택했다고 주석에 기재됨.

**무엇을**: loginName 기준 localStorage 키에 '대기' 표시를 남기는 markOnboardingPending과, 표시를 읽고 지워 한 번만 true를 반환하는 consumeOnboardingPending 두 함수를 새로 추가했다.

**어떻게**: 키는 접두사와 소문자·trim된 로그인명으로 구성되며 저장·삭제 시 try/catch로 저장소 오류를 무시한다. 다른 기기에서는 표시가 없어 이동하지 않는다는 한계가 주석에 있다. 호출부 코드는 이 diff에 없어 실제 연결은 확인되지 않는다.

- 근거 파일: [youth_guide/src/utils/onboardingFlag.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/2df3c36da30c5e95dbe3b80bda184bbfe232fc83/youth_guide/src/utils/onboardingFlag.js)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
