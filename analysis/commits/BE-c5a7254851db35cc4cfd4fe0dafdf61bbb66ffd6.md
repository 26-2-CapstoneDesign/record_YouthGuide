# 12.07 : V19·V20 이후 깨지던 MySQL 테스트 데이터 넣기 수정

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-27 03:57 KST (`2026-11-26T18:57:45Z`)
- 커밋 시각: 2026-11-27 03:57 KST (`2026-11-26T18:57:45Z`)
- 커미터: eoyan
- 원본: [커밋 `c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6)

## 변경 파일

- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/user/repository/ProfileImageAgeBandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/user/repository/ProfileImageAgeBandMySqlTest.java)

**왜**: V19·V20 마이그레이션으로 member·community_post 열 개수가 바뀌어 열 이름 없는 INSERT가 깨졌고, LAST_INSERT_ID()는 연결마다 달라 0이 되는 문제가 드러남.

**무엇을**: AdminReportCommandMySqlTest·AdminReportQueryMySqlTest의 member·community_post INSERT에 열 이름을 명시하고, ProfileImageAgeBandMySqlTest에서 LAST_INSERT_ID() 대신 MAX(post_id)로 방금 넣은 글 번호를 조회하도록 변경.

**어떻게**: 열 이름 지정으로 열 순서·개수 변화에 영향받지 않게 됨. MAX(post_id)는 테스트 격리 전제에서 최신 글을 가리키지만 동시 삽입 환경에서는 보장되지 않음. 전체 테스트 실행 결과는 diff에 없어 확인 불가.

- 근거 파일: [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java), [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java), [youth-guide-api/src/test/java/com/youthguide/api/user/repository/ProfileImageAgeBandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/user/repository/ProfileImageAgeBandMySqlTest.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
