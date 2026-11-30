# Merge pull request #28 from 26-2-CapstoneDesign/fix/admin-report-preserve-updated-at

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-06 02:35 KST (`2026-11-06T02:35:23+09:00`)
- 커밋 시각: 2026-11-06 02:35 KST (`2026-11-06T02:35:23+09:00`)
- 커미터: GitHub
- 원본: [커밋 `87feef010b2debc098b8c92ec36a5b9c9cbc5b4e`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e)

## 변경 파일

- `A` [youth-guide-api/docs/worklogs/WBS-13-03-UPDATED-AT__codex__20261103T155152Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e/youth-guide-api/docs/worklogs/WBS-13-03-UPDATED-AT__codex__20261103T155152Z.md)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminReportCommandRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminReportCommandRepository.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java)
- `M` [youth-guide-api/src/test/resources/admin-reports/baseline.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e/youth-guide-api/src/test/resources/admin-reports/baseline.sql)

**왜**: 관리자 신고 조치(숨김 등) 시 MySQL의 updated_at ON UPDATE 자동 갱신으로 게시글 수정 시각이 바뀌는 문제가 드러난다. 커밋 메시지와 수정 코드 주석이 이 목적을 뒷받침한다.

**무엇을**: AdminReportCommandRepository.updatePost에서 updated_at = updated_at을 명시해 조치 시 수정 시각을 유지하도록 했다. 테스트 스키마에 ON UPDATE 설정을 추가하고, 신고 처리 후 updated_at 보존을 검증하는 assertion을 추가했다.

**어떻게**: 명시적 자기 대입으로 MySQL 자동 갱신이 억제된다. 변경은 updatePost 한 메서드와 테스트 스키마·테스트에 국한된다. 다른 관리자 쿼리나 실운영 스키마 영향은 diff에 없어 확인되지 않는다. 워크로그상 14개 테스트는 조건부 제외되었다.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminReportCommandRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminReportCommandRepository.java), [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java), [youth-guide-api/src/test/resources/admin-reports/baseline.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/87feef010b2debc098b8c92ec36a5b9c9cbc5b4e/youth-guide-api/src/test/resources/admin-reports/baseline.sql)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
