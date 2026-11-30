# 13.18 : 운영 개요 latestImports 추가 (슬라이스 7, 13.21 §2.3 선택 A 완성)

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-08 03:04 KST (`2026-11-08T03:04:23+09:00`)
- 커밋 시각: 2026-11-08 03:04 KST (`2026-11-08T03:04:23+09:00`)
- 커미터: upbit123
- 원본: [커밋 `df1ae0a8ac0902c5bafa842c65674c8fdddb35cb`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb)

## 변경 파일

- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminLatestImportResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminLatestImportResponse.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminOverviewResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminOverviewResponse.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminOverviewRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminOverviewRepository.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminOverviewService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminOverviewService.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/controller/AdminOverviewControllerTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/test/java/com/youthguide/api/admin/controller/AdminOverviewControllerTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminOverviewMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminOverviewMySqlTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminOverviewTransactionMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminOverviewTransactionMySqlTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminOverviewServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/test/java/com/youthguide/api/admin/service/AdminOverviewServiceTest.java)

**왜**: PRD §5.9 최종 계약에 맞춰 운영 개요에 대상별 최근 수집 미리보기 상태를 노출하기 위함이다. 13.21 스펙 선택 A의 보류분을 완성한다는 근거가 커밋 제목과 본문에 있다.

**무엇을**: AdminLatestImportResponse DTO 신규 추가, AdminOverviewResponse에 latestImports 필드 추가, AdminOverviewRepository.latestImports()로 대상별 최근 1건 조회, AdminOverviewService에서 stale 판정을 응답에만 적용하도록 연결했다.

**어떻게**: 조회는 대상별 status_changed_at DESC 최신 1건을 읽고, 서비스가 ImportStalePolicy로 진행 중 상태의 stale 여부를 응답에만 반영해 DB는 갱신하지 않는다. 컨트롤러·서비스·격리 MySQL 테스트가 함께 갱신됐다. diff가 일부만 제공되어 AdminOverviewServiceTest 등 일부 파일의 본문은 확인하지 못했다.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminLatestImportResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminLatestImportResponse.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminOverviewResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/dto/AdminOverviewResponse.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminOverviewRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/repository/AdminOverviewRepository.java), [youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminOverviewService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/main/java/com/youthguide/api/admin/service/AdminOverviewService.java), [youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminOverviewMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/df1ae0a8ac0902c5bafa842c65674c8fdddb35cb/youth-guide-api/src/test/java/com/youthguide/api/admin/repository/AdminOverviewMySqlTest.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
