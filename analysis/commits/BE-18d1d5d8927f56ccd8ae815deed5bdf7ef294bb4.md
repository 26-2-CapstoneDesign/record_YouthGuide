# 13.20 : 관리자 운영 이력 목록·상세 조회 API 구현

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-06 14:28 KST (`2026-11-06T14:28:24+09:00`)
- 커밋 시각: 2026-11-06 14:28 KST (`2026-11-06T14:28:24+09:00`)
- 커미터: upbit123
- 원본: [커밋 `18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4)

## 변경 파일

- `M` [youth-guide-api/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/docs/CURRENT_STATE.md)
- `M` [youth-guide-api/docs/FEATURE_STATUS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/docs/FEATURE_STATUS.md)
- `A` [youth-guide-api/docs/features/WBS-13-20-AUDIT-READ.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/docs/features/WBS-13-20-AUDIT-READ.md)
- `A` [youth-guide-api/docs/PRD-ADMIN.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/docs/PRD-ADMIN.md)
- `A` [youth-guide-api/docs/worklogs/WBS-13-20-AUDIT-READ__claude-code__20261106T044211Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/docs/worklogs/WBS-13-20-AUDIT-READ__claude-code__20261106T044211Z.md)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminAuditQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminAuditQueryController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogDetailResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogDetailResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogSearch.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogSearch.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminAuditQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminAuditQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminAuditQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminAuditQueryService.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java)
- `A` [youth-guide-api/src/main/resources/db/migration/V9__add_admin_audit_log_created_index.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/resources/db/migration/V9__add_admin_audit_log_created_index.sql)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/admin/controller/AdminAuditQueryControllerTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/test/java/com/youthguide/api/admin/controller/AdminAuditQueryControllerTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminAuditQueryMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminAuditQueryMySqlTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/RestoredSchemaFlywayTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/RestoredSchemaFlywayTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminAuditQueryServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminAuditQueryServiceTest.java)

**왜**: 관리자 운영 이력을 조회할 수 없어 신고·숨김 등 변경 기록을 FE가 확인할 수 없었음. PR 문서(PRD-ADMIN §3)상 13.20은 13.03 이력 화면 실연결의 선행 과제로 명시됨.

**무엇을**: GET /api/v1/admin/audit-logs 조건 검색·페이지 목록, GET /api/v1/admin/audit-logs/{auditId} 상세 API, AUDIT_LOG_NOT_FOUND 오류 코드, V9 (created_at, audit_id) 인덱스 및 Flyway 테스트 마이그레이션 수 갱신을 추가함.

**어떻게**: 컨트롤러→서비스→NamedParameterJdbcTemplate 리포지토리 계층으로 구현됨을 파일명으로 확인. 다만 diff가 일부만 제공되어 검색 조건 SQL·인덱스 활용 여부·권한 검증 세부는 확인 불가. 상태는 로컬 구현·리뷰 전이며 배포·공용 DB 적용은 미실행.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminAuditQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/controller/AdminAuditQueryController.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminAuditQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminAuditQueryService.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminAuditQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminAuditQueryRepository.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogSearch.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminAuditLogSearch.java), [youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java), [youth-guide-api/src/main/resources/db/migration/V9__add_admin_audit_log_created_index.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/main/resources/db/migration/V9__add_admin_audit_log_created_index.sql), [youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminAuditQueryServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/18d1d5d8927f56ccd8ae815deed5bdf7ef294bb4/youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminAuditQueryServiceTest.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
