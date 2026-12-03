# 공공데이터 수집·미리보기 (WBS 13.17)

- 기능 ID: `WBS-13-17-IMPORT-PREVIEW`

## 저장소별 기능 분석

### BackEnd

운영자가 Q-Net 자격증 목록·시험일정을 서비스에 반영하기 전에 항목 단위(NEW/CHANGED/UNCHANGED/EXCLUDED)로 미리 보는 API 4개(POST 1, GET 3)를 비동기(202 + 폴링) 모델로 구현했다. V12 테이블 2개, ErrorCode 3개, 기존 동기화의 판정 로직을 Planner 2개로 추출해 공유하고, 개발용 동기화 컨트롤러를 삭제했다. 단위·WebMvc·격리 MySQL 테스트가 통과했고 PR 검토가 남았다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/features/WBS-13-17-IMPORT-PREVIEW.md)

문서화된 코드 연결:

- AdminImportPreviewController → AdminImportPreviewService
- AsyncImportRunner → ImportPreviewWorker
- CertificateSyncService.persist / ExamScheduleSyncService.persist → CertificateListPlanner / ExamSchedulePlanner

## 관련 작업

- [WBS-13-17-IMPORT-PREVIEW](../work/AUTO-BE-WBS-13-17-IMPORT-PREVIEW.md)

## 기록 문서 변경 커밋

- 2026-11-08 02:49 KST · [upbit123](../people/e18eadd07160.md) · [13.17 : 수집 미리보기 기록 갱신 (feature·worklog·FEATURE_STATUS·CURRENT_STATE·TERMS·SPEC-ADMIN §0) (슬라이스 9)](../commits/BE-9dcb285cd91b8e2cb837308d66c229b11ad0763f.md)
- 2026-11-08 02:51 KST · [upbit123](../people/e18eadd07160.md) · [13.17 : PR #48 링크를 기능 기록에 반영](../commits/BE-d5ae620316bb215467c972fb1d0dbe8fdedab43c.md)
- 2026-11-08 10:46 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #48 from 26-2-CapstoneDesign/jh-13-17-import-preview](../commits/BE-c9a58fdd3cca29f4542912c4fc94f1a2d0bfd4cf.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
