# 미리보기 반영·재시도·실행 이력 (WBS 13.18)

- 기능 ID: `WBS-13-18-IMPORT-EXECUTION`

## 저장소별 기능 분석

### BackEnd

READY 미리보기를 저장된 항목만으로 서비스 데이터에 반영하는 apply, APPLY_FAILED 를 다시 시도하는 retry, 수집·반영 실행 이력 조회 GET /imports/runs 를 구현했다. 반영은 한 트랜잭션이며 before 값과 현재 DB 가 다르면 전체 실패한다. 운영 개요에 latestImports 를 추가해 13.21 의 단계 계약을 완성했다. 마이그레이션 없음. 단위·WebMvc·격리 MySQL 테스트가 통과했고 PR(13.17 위 스택) 검토가 남았다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/de41e6c9345f9738be56a78abe7d219b031e0500/youth-guide-api/docs/features/WBS-13-18-IMPORT-EXECUTION.md)

문서화된 코드 연결:

- AdminImportExecutionController → AdminImportExecutionService
- AsyncImportRunner → ImportApplyWorker
- AdminImportExecutionController → AdminImportRunQueryRepository

## 관련 작업

- [WBS-13-18-IMPORT-EXECUTION](../work/AUTO-BE-WBS-13-18-IMPORT-EXECUTION.md)

## 기록 문서 변경 커밋

- 2026-11-08 03:08 KST · [upbit123](../people/e18eadd07160.md) · [13.18 : 반영·재시도·실행 이력 기록 갱신 (feature·worklog·FEATURE_STATUS·CURRENT_STATE·PRD §5.9·SPEC-ADMIN §0·13.21 기록) (슬라이스 8)](../commits/BE-79281f7307ff0c58f2399e9a77bc97d52dde4cde.md)
- 2026-11-08 03:08 KST · [upbit123](../people/e18eadd07160.md) · [13.18 : PR #49 링크를 기능 기록에 반영](../commits/BE-7a5475245959ff8a16bb92418229b047e46a817f.md)
- 2026-11-08 10:50 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #50 from 26-2-CapstoneDesign/jh-13-18-import-execution](../commits/BE-3fd34a3254f70b247718be4187109a2f79555254.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
