# 개발용 동기화 주소 잠금 (WBS 13.00, 모듈 S0 dev-sync-lockdown)

- 기능 ID: `WBS-13-00-DEV-SYNC-LOCKDOWN`

## 저장소별 기능 분석

### BackEnd

공개 상태였던 /api/v1/dev/** (공공데이터 동기화 실행)를 SecurityConfig에서 관리자 전용 + CSRF 필수로 바꿨다. AdminMeSecurityTest에 401·403·CSRF 403·관리자 통과 케이스를 추가해 통과했고, PR 검토가 남았다. 기능 추가·AdminSyncController 수정은 없다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/de41e6c9345f9738be56a78abe7d219b031e0500/youth-guide-api/docs/features/WBS-13-00-DEV-SYNC-LOCKDOWN.md)

문서화된 코드 연결:

- src/main/java/com/youthguide/api/global/config/SecurityConfig.java → src/main/java/com/youthguide/api/admin/service/AdminAccessService.java

## 관련 작업

- [WBS-13-00-DEV-SYNC-LOCKDOWN](../work/AUTO-BE-WBS-13-00-DEV-SYNC-LOCKDOWN.md)

## 기록 문서 변경 커밋

- 2026-11-07 05:48 KST · [upbit123](../people/e18eadd07160.md) · [13.00 : 기능 기록·worklog·현황 문서 갱신](../commits/BE-3266f1ba310d12a4c096b113b1b80b9c696a06c2.md)
- 2026-11-07 06:30 KST · [upbit123](../people/e18eadd07160.md) · [fix : 개발용 Q-Net 진단 GET 보호 테스트 추가와 13.00 문서 범위 정정](../commits/BE-5829607047e2346bdfb3f9ca3bd68202a6751d63.md)
- 2026-11-07 06:55 KST · [upbit123](../people/e18eadd07160.md) · [merge: 13.00 개발용 동기화 잠금 (#38, 후속 #42)](../commits/BE-a0fc7b4e02c49163cb36069b05e078a80e0e9c00.md)
- 2026-11-07 07:14 KST · [upbit123](../people/e18eadd07160.md) · [merge: 교차검증 후속 #42 반영](../commits/BE-3727a784eb05797de1b5a5a9503408844479c436.md)
- 2026-11-08 01:18 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #45 from 26-2-CapstoneDesign/integration/admin-13-review-followups](../commits/BE-f147f418a55b66ca179b02a6cf86c483ff17769a.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
