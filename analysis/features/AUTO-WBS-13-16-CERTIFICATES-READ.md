# 관리자 자격증 조회 (WBS 13.16)

- 기능 ID: `WBS-13-16-CERTIFICATES-READ`

## 저장소별 기능 분석

### BackEnd

관리자 자격증 목록·상세·회차(최신 revision 일정)·변경 이력 조회 API 4개를 읽기 전용으로 구현했다. 새 테이블·ErrorCode·마이그레이션 없음. WebMvc·서비스 단위·격리 MySQL 테스트 35건이 통과했고(전체 482건 중 실패는 앱 DB 미연결 contextLoads 1건) PR 검토가 남았다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/de41e6c9345f9738be56a78abe7d219b031e0500/youth-guide-api/docs/features/WBS-13-16-CERTIFICATES-READ.md)

문서화된 코드 연결:

- AdminCertificateQueryController → AdminCertificateQueryRepository

## 관련 작업

- [WBS-13-16-CERTIFICATES-READ](../work/AUTO-BE-WBS-13-16-CERTIFICATES-READ.md)

## 기록 문서 변경 커밋

- 2026-11-07 06:05 KST · [upbit123](../people/e18eadd07160.md) · [13.16 : 기능 기록·작업 로그·용어(sourceKey·revision) 등록](../commits/BE-f809798b10a7584e6454d4e3b64f56c8a97d6e6b.md)
- 2026-11-07 06:07 KST · [upbit123](../people/e18eadd07160.md) · [13.16 : PR #40 번호 기록](../commits/BE-e3c8f38ac79cb355c3e52ba85e0b6996ff48f700.md)
- 2026-11-07 06:29 KST · [upbit123](../people/e18eadd07160.md) · [fix : 관리자 자격증 검색어 길이를 strip 후 code point로만 검사 (WBS 13.16)](../commits/BE-2d2319ef3e08b2d69a830119469a28b9e796de29.md)
- 2026-11-07 06:56 KST · [upbit123](../people/e18eadd07160.md) · [merge: 13.16 관리자 자격증 조회 (#40, 후속 #44)](../commits/BE-67b37b0def2bc09bed4b5c813b7fa14cddee663c.md)
- 2026-11-07 07:14 KST · [upbit123](../people/e18eadd07160.md) · [merge: 교차검증 후속 #44 반영](../commits/BE-0d657d9f034869e7aa0b8221085674cfadac1374.md)
- 2026-11-08 01:18 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #45 from 26-2-CapstoneDesign/integration/admin-13-review-followups](../commits/BE-f147f418a55b66ca179b02a6cf86c483ff17769a.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
