# 관리자 게시글·신고 조회 (WBS 13.13)

- 기능 ID: `WBS-13-13-REPORTS-READ`

## 저장소별 기능 분석

### BackEnd

관리자 신고 게시글별 목록·원문·개별 신고 조회를 구현했고 PR 17로 jh에 병합됐다. 공용 DB 기준 마이그레이션은 V4~V8로 재배치됐다. 정식 사람 검토와 공용 DB 적용은 남아 있다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/de41e6c9345f9738be56a78abe7d219b031e0500/youth-guide-api/docs/features/WBS-13-13-REPORTS-READ.md)

문서화된 코드 연결:

- src/main/java/com/youthguide/api/admin/controller/AdminReportQueryController.java → src/main/java/com/youthguide/api/admin/service/AdminReportQueryService.java
- src/main/java/com/youthguide/api/admin/service/AdminReportQueryService.java → src/main/java/com/youthguide/api/admin/repository/AdminReportQueryRepository.java

## 관련 작업

- [WBS-13-13-REPORTS-READ](../work/AUTO-BE-WBS-13-13-REPORTS-READ.md)

## 기록 문서 변경 커밋

- 2026-10-26 05:06 KST · [upbit123](../people/e18eadd07160.md) · [13.13 : 조회 API 계약과 마이그레이션·통합 검증 기록](../commits/BE-18f3375350d7b2287c6a02543ae8fd020d240181.md)
- 2026-10-26 05:12 KST · [upbit123](../people/e18eadd07160.md) · [13.13 : PR 게시 및 최종 검증 상태 기록](../commits/BE-0af6f6bcafe415e667b929f34e9a577b28fc3e65.md)
- 2026-11-06 02:37 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #20 from 26-2-CapstoneDesign/jh-13-03-report-actions](../commits/BE-0007192af027006eb00809444ffaffaa503c9e95.md)
- 2026-11-07 02:26 KST · [upbit123](../people/e18eadd07160.md) · [docs: sync WBS 13.13 docs with merged jh state](../commits/BE-ee9c034871ee4100d00007c102b73cfbf74a2db1.md)
- 2026-11-07 04:29 KST · [upbit123](../people/e18eadd07160.md) · [merge: jh(#31) 및 #32 후속 수정 반영, CURRENT_STATE 충돌 해결](../commits/BE-85678f773c96233230f9f32ae426e21ebcf84da0.md)
- 2026-11-07 04:30 KST · [upbit123](../people/e18eadd07160.md) · [merge: jh(#31), #32, #30 반영](../commits/BE-f153519d0ad3e42cbed70af583e4da9bfa21957f.md)
- 2026-11-07 04:32 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #32 from 26-2-CapstoneDesign/fix/jh-13-13-review-followups](../commits/BE-c0219b6acad4882eef3eba7ce86de468447032a0.md)
- 2026-11-07 04:49 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #36 from 26-2-CapstoneDesign/jh](../commits/BE-edca0d75b248a9130fcfcc6070bc2f11704b063d.md)
- 2026-11-07 17:44 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-89fb5611ebc8e1606f5813a62ae86273f35e8e3a.md)
- 2026-11-07 21:30 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-05-02-ncs-query](../commits/BE-ff83f10bc12d80767bbcfadb4246599bd355b80e.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
