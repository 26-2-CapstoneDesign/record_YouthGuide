# Merge pull request #4 from 26-2-CapstoneDesign/feature-09-01-review-query

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [hyewon](../people/4983bcd26db5.md)
- 작성 시각: 2026-10-11 12:03 KST (`2026-10-11T12:03:28+09:00`)
- 커밋 시각: 2026-10-11 12:03 KST (`2026-10-11T12:03:28+09:00`)
- 커미터: GitHub
- 원본: [커밋 `1acc8257fef448dd1d32ed71d24daebc5e4e5bdd`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd)

## 변경 파일

- `M` [youth-guide-api/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/docs/CURRENT_STATE.md)
- `M` [youth-guide-api/docs/FEATURE_STATUS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/docs/FEATURE_STATUS.md)
- `A` [youth-guide-api/docs/features/WBS-09-01-REVIEW-QUERY.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/docs/features/WBS-09-01-REVIEW-QUERY.md)
- `A` [youth-guide-api/docs/worklogs/WBS-09-01-PR-REVIEW__codex__20261010T145026Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/docs/worklogs/WBS-09-01-PR-REVIEW__codex__20261010T145026Z.md)
- `A` [youth-guide-api/docs/worklogs/WBS-09-01-PUBLIC-QUERY__codex__20261010T160825Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/docs/worklogs/WBS-09-01-PUBLIC-QUERY__codex__20261010T160825Z.md)
- `A` [youth-guide-api/docs/worklogs/WBS-09-01-REVIEW-QUERY__codex__20261010T101546Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/docs/worklogs/WBS-09-01-REVIEW-QUERY__codex__20261010T101546Z.md)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/domain/CommunityPost.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/domain/CommunityPost.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/domain/CommunityPostKind.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/domain/CommunityPostKind.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostAuthorResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostAuthorResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostDetailResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostDetailResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostPageResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostPageResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostSummaryResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostSummaryResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/CommunityPostDetailProjection.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/CommunityPostDetailProjection.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/CommunityPostSummaryProjection.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/CommunityPostSummaryProjection.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/support/LikePatternEscaper.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/support/LikePatternEscaper.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQueryControllerTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQueryControllerTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQuerySecurityTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQuerySecurityTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryMySqlIntegrationTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryMySqlIntegrationTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostQueryServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostQueryServiceTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/review/support/LikePatternEscaperTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/support/LikePatternEscaperTest.java)

## 왜

PR 리뷰에서 지적된 page·size 음수·0 입력 처리 누락을 보완하고, 시험후기 목록·검색·상세 GET을 비로그인 공개하기 위한 변경이다. 근거는 PR 리뷰 worklog와 feature 문서의 AC-08·AC-09 기록이다.

## 무엇을

목록 page>=0, size>=1 검증을 추가하고 INVALID_INPUT 공통 400 응답으로 처리했다. SecurityConfig에서 시험후기 목록·검색·상세 GET만 공개하고 쓰기 및 다른 community 경로는 인증을 유지하도록 했다.

## 어떻게

Controller 검증 실패 시 Service를 호출하지 않으며, GlobalExceptionHandler가 공통 ErrorResponse로 변환한다. review·user 회귀 테스트와 assemble 통과가 기록되었으나 diff가 일부만 제공되어 전체 변경 효과는 확인 범위 밖이다.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java), [youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java), [youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java), [youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQueryControllerTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQueryControllerTest.java), [youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQuerySecurityTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQuerySecurityTest.java), [youth-guide-api/docs/features/WBS-09-01-REVIEW-QUERY.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/1acc8257fef448dd1d32ed71d24daebc5e4e5bdd/youth-guide-api/docs/features/WBS-09-01-REVIEW-QUERY.md)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
