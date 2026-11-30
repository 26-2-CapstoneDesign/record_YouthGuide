# WBS 01.03-modify-001 없는 주소 404 응답 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-01-03-MODIFY-001-NOT-FOUND`
- 원본 기록 시각: 2026-11-01T13:15:00Z
- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `STATIC_ONLY`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

없는 API 주소를 호출하면 GlobalExceptionHandler의 Exception 처리로 넘어가 500 INTERNAL_ERROR가 나가던 문제를 고쳤다. NoHandlerFoundException·NoResourceFoundException을 404 NOT_FOUND로 응답한다. 기존 405 METHOD_NOT_ALLOWED 처리와 같은 방식이며 DB·SecurityConfig 변경은 없다. Gradle 테스트는 사용자 환경에서 실행 필요.

## 원본 작업 기록

- 2026-11-01T13:15:00Z · [WBS 01.03-modify-001 없는 주소 404 응답 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e36dda96b198ed8dc1c08bc09ebd05d2708a150c/youth-guide-api/docs/worklogs/WBS-01-03-MODIFY-001-NOT-FOUND__claude__20261101T131500Z.md)

## 기록 문서 변경 커밋

- 2026-11-01 22:14 KST · [eoyan](../people/246b1d12d2ef.md) · [01.03-modify-001 : 없는 주소 요청을 500 대신 404로 응답](../commits/BE-a317a108f1457f8ff28750a03a674e9c380062a8.md)
- 2026-11-02 14:09 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #26 from 26-2-CapstoneDesign/feature-01-03-modify-001-not-found](../commits/BE-b7e247c134f057a0a3d146e5e628bdf473b16ee1.md)
- 2026-11-05 09:23 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-04-home-upcoming-schedule](../commits/BE-c67162fe44d1f97f2b244ddd74282b6440d798e6.md)
- 2026-11-07 04:44 KST · [upbit123](../people/e18eadd07160.md) · [merge: develop을 jh에 반영 (금칙어 필터·이용 제한 가드 병합)](../commits/BE-125a46d940510e9a5467e118102eb51202796eed.md)
- 2026-11-07 21:30 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-05-02-ncs-query](../commits/BE-ff83f10bc12d80767bbcfadb4246599bd355b80e.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
