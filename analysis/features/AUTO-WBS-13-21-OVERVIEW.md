# 관리자 운영 개요 (WBS 13.21)

- 기능 ID: `WBS-13-21-OVERVIEW`

## 저장소별 기능 분석

### BackEnd

관리자 첫 화면용 운영 개요 API(GET /api/v1/admin/overview)를 구현했다. 미처리 신고·숨김 후기·유효 제한 회원 수 3개와 최근 운영 이력 10건을 한 REPEATABLE_READ 스냅샷에서 읽는다. latestImports 는 선택 A 에 따라 이 PR 에 넣지 않고 13.18 에서 추가한다. WebMvc·단위·격리 MySQL 테스트를 통과했고 PR(base develop)·사람 검토가 남았다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e36dda96b198ed8dc1c08bc09ebd05d2708a150c/youth-guide-api/docs/features/WBS-13-21-OVERVIEW.md)

문서화된 코드 연결:

- AdminOverviewController → AdminOverviewRepository
- AdminOverviewService → AdminAuditQueryService

## 관련 작업

- [WBS-13-21-OVERVIEW](../work/AUTO-BE-WBS-13-21-OVERVIEW.md)

## 기록 문서 변경 커밋

- 2026-11-07 05:55 KST · [upbit123](../people/e18eadd07160.md) · [13.21 : 운영 개요 기능 기록·작업 로그·현황 갱신](../commits/BE-30bd66107efee2c279dfb8640d49bd397e82052d.md)
- 2026-11-07 06:55 KST · [upbit123](../people/e18eadd07160.md) · [test : 운영 개요가 트랜잭션 프록시를 거쳐 한 스냅샷에서 읽는지 검증 (WBS 13.21)](../commits/BE-7e4c1c725edf2b9897d03e1a68d10c78344ae9f9.md)
- 2026-11-07 06:56 KST · [upbit123](../people/e18eadd07160.md) · [merge: 13.21 관리자 운영 개요 (#39, 후속 #43)](../commits/BE-da412bd916ec63e7de7842d6709dfb7ac2b278c4.md)
- 2026-11-07 07:14 KST · [upbit123](../people/e18eadd07160.md) · [merge: 교차검증 후속 #43 반영](../commits/BE-596eb7fe9c2b1eab5f8ad354c6eee7760dfc5149.md)
- 2026-11-08 01:18 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #45 from 26-2-CapstoneDesign/integration/admin-13-review-followups](../commits/BE-f147f418a55b66ca179b02a6cf86c483ff17769a.md)
- 2026-11-08 03:08 KST · [upbit123](../people/e18eadd07160.md) · [13.18 : 반영·재시도·실행 이력 기록 갱신 (feature·worklog·FEATURE_STATUS·CURRENT_STATE·PRD §5.9·SPEC-ADMIN §0·13.21 기록) (슬라이스 8)](../commits/BE-79281f7307ff0c58f2399e9a77bc97d52dde4cde.md)
- 2026-11-08 10:50 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #50 from 26-2-CapstoneDesign/jh-13-18-import-execution](../commits/BE-3fd34a3254f70b247718be4187109a2f79555254.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
