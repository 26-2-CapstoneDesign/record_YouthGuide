# merge: 13.16 관리자 자격증 조회 (#40, 후속 #44)

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-07 06:56 KST (`2026-11-07T06:56:21+09:00`)
- 커밋 시각: 2026-11-07 06:56 KST (`2026-11-07T06:56:21+09:00`)
- 커미터: upbit123
- 원본: [커밋 `67b37b0def2bc09bed4b5c813b7fa14cddee663c`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/67b37b0def2bc09bed4b5c813b7fa14cddee663c)

## 변경 파일

- `M` [youth-guide-api/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/CURRENT_STATE.md)
- `M` [youth-guide-api/docs/FEATURE_STATUS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/FEATURE_STATUS.md)
- `A` [youth-guide-api/docs/features/WBS-13-16-CERTIFICATES-READ.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/features/WBS-13-16-CERTIFICATES-READ.md)
- `A` [youth-guide-api/docs/SPEC-13-16-CERTIFICATES-READ.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/SPEC-13-16-CERTIFICATES-READ.md)
- `M` [youth-guide-api/docs/SPEC-ADMIN.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/SPEC-ADMIN.md)
- `M` [youth-guide-api/docs/TERMS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/TERMS.md)
- `A` [youth-guide-api/docs/worklogs/WBS-13-16-CERTIFICATES-READ__claude-code__20261106T210121Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/worklogs/WBS-13-16-CERTIFICATES-READ__claude-code__20261106T210121Z.md)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminCertificateQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminCertificateQueryController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminCertificateDetailResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminCertificateDetailResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminCertificateResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminCertificateResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminCertificateSourceKeyResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminCertificateSourceKeyResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminExamEventResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminExamEventResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminExamSessionResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminExamSessionResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminScheduleChangeResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminScheduleChangeResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminScheduleChangesResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminScheduleChangesResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminSourceKeyChangeResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminSourceKeyChangeResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminCertificateHeaderRow.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminCertificateHeaderRow.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminCertificateQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminCertificateQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminSessionEventRow.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminSessionEventRow.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminCertificateQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminCertificateQueryService.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/admin/controller/AdminCertificateQueryControllerTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/test/java/com/youthguide/api/admin/controller/AdminCertificateQueryControllerTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminCertificateQueryMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminCertificateQueryMySqlTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminCertificateQueryServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminCertificateQueryServiceTest.java)
- `A` [youth-guide-api/src/test/resources/admin-certificates/baseline.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/test/resources/admin-certificates/baseline.sql)

**왜**: 13.16 자격증 조회 기능을 develop에 병합하면서 관리자가 공공데이터 자격증의 출처·회차·일정 변경 이력을 확인할 수 있도록 하기 위함. 근거: SPEC-13-16 §1 목표 명시. 충돌 문서(CURRENT_STATE, FEATURE_STATUS) 해소 흔적 있음.

**무엇을**: 관리자 자격증 조회 API 4종(목록·상세·회차·변경이력)과 DTO·서비스·리포지토리·테스트를 추가. 읽기 전용이며 새 테이블 없음. 공개 API 코드는 변경 없음. 상세 구현 본문은 diff 일부만 제공되어 확인 불가.

**어떻게**: AdminCertificateQueryController가 AdminCertificateQueryService를 호출하고 native SQL 리포지토리로 조회. 최신 revision은 MAX(revision_no) 서브쿼리, payload 미노출. partial diff라 컨트롤러·리포지토리 구현과 테스트 본문은 검증 불가. 문서 상태만 확인됨.

- 근거 파일: [youth-guide-api/docs/SPEC-13-16-CERTIFICATES-READ.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/SPEC-13-16-CERTIFICATES-READ.md), [youth-guide-api/docs/FEATURE_STATUS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/FEATURE_STATUS.md), [youth-guide-api/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/docs/CURRENT_STATE.md), [youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminCertificateQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminCertificateQueryController.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminCertificateQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminCertificateQueryService.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminCertificateQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/67b37b0def2bc09bed4b5c813b7fa14cddee663c/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminCertificateQueryRepository.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
