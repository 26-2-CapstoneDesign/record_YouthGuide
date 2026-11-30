# Merge branch 'develop' into test/07-05-07-06-mypage-mysql-integration

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [kklannd100](../people/4983bcd26db5.md)
- 작성 시각: 2026-11-12 02:58 KST (`2026-11-12T02:58:53+09:00`)
- 커밋 시각: 2026-11-12 02:58 KST (`2026-11-12T02:58:53+09:00`)
- 커미터: kklannd100
- 원본: [커밋 `b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc)

## 변경 파일

- `M` [youth-guide-api/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/CURRENT_STATE.md)
- `M` [youth-guide-api/docs/FEATURE_STATUS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/FEATURE_STATUS.md)
- `A` [youth-guide-api/docs/features/WBS-07-05-HIDDEN-POSTS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/features/WBS-07-05-HIDDEN-POSTS.md)
- `A` [youth-guide-api/docs/worklogs/WBS-07-05-HIDDEN-POSTS__claude-code__20261109T105743Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/worklogs/WBS-07-05-HIDDEN-POSTS__claude-code__20261109T105743Z.md)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/Certificate.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/Certificate.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/CertificateGrade.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/CertificateGrade.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/certificate/service/CertificateSyncService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/certificate/service/CertificateSyncService.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CertificateRecommendController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CertificateRecommendController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/dto/CertificateRecommendResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/home/dto/CertificateRecommendResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/review/controller/MyCommunityPostQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/controller/MyCommunityPostQueryController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/dto/MyCommunityPostDetailResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/dto/MyCommunityPostDetailResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/dto/MyCommunityPostPageResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/dto/MyCommunityPostPageResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/dto/MyCommunityPostSummaryResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/dto/MyCommunityPostSummaryResponse.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/MyCommunityPostDetailProjection.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/MyCommunityPostDetailProjection.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/MyCommunityPostSummaryProjection.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/repository/projection/MyCommunityPostSummaryProjection.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java)
- `A` [youth-guide-api/src/main/resources/db/migration/V11__add_certificate_classification.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/resources/db/migration/V11__add_certificate_classification.sql)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/certificate/domain/CertificateGradeTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/certificate/domain/CertificateGradeTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQuerySecurityTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/review/controller/CommunityPostQuerySecurityTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/review/controller/MyCommunityPostQueryControllerTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/review/controller/MyCommunityPostQueryControllerTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryMySqlIntegrationTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryMySqlIntegrationTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/review/repository/CommunityPostQueryRepositoryTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/review/repository/MyCommunityPostHiddenMySqlIntegrationTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/review/repository/MyCommunityPostHiddenMySqlIntegrationTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostQueryServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostQueryServiceTest.java)

## 왜

develop 병합 PR #54(숨김 게시글)와 FEATURE_STATUS.md·CURRENT_STATE.md 충돌을 해결하는 병합 커밋이다. 두 기능 항목을 모두 유지하고 CURRENT_STATE.md updated_at을 늦은 값으로 맞추는 것이 목적으로, 커밋 메시지에 명시되어 있다.

## 무엇을

충돌 문서 2개의 병합 결과를 담고, 숨김 게시글 기능(WBS-07-05-HIDDEN-POSTS) 문서·워크로그와 마이페이지 목록·상세 API 및 숨김 사유 조회 관련 소스·테스트를 포함한다. 작성자 전용 DTO·Projection과 사유 서브쿼리 구현이 diff에 드러난다.

## 어떻게

CURRENT_STATE.md에 HIDDEN-POSTS 활성 작업이, FEATURE_STATUS.md에 해당 기능 항목이 추가됐다. 제공된 diff는 일부 문서와 일부 파일 내용뿐이라 Java 소스·테스트·V11 마이그레이션의 실제 동작은 확인 범위 밖이다. 충돌 해결 방식이 두 항목 유지인지 여부는 diff 일부로만 판단했다.

- 근거 파일: [youth-guide-api/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/CURRENT_STATE.md), [youth-guide-api/docs/FEATURE_STATUS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/FEATURE_STATUS.md), [youth-guide-api/docs/features/WBS-07-05-HIDDEN-POSTS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/features/WBS-07-05-HIDDEN-POSTS.md), [youth-guide-api/docs/worklogs/WBS-07-05-HIDDEN-POSTS__claude-code__20261109T105743Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/docs/worklogs/WBS-07-05-HIDDEN-POSTS__claude-code__20261109T105743Z.md), [youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java), [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
