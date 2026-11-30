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

## AI 분석

- 작업: MySQL 테스트의 member·community_post 데이터 삽입을 명시적 컬럼 지정 방식으로 바꾸고, 생성 글 ID 조회를 MAX(post_id)로 변경함.
- 코드상 기여: 커밋 작성자는 세 테스트 파일의 INSERT 구문을 수정함. 연결마다 LAST_INSERT_ID가 0이 되는 문제를 주석과 함께 우회함.
- 근거 파일: [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportCommandMySqlTest.java), [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminReportQueryMySqlTest.java), [youth-guide-api/src/test/java/com/youthguide/api/user/repository/ProfileImageAgeBandMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5a7254851db35cc4cfd4fe0dafdf61bbb66ffd6/youth-guide-api/src/test/java/com/youthguide/api/user/repository/ProfileImageAgeBandMySqlTest.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
