# PR #8: feat: 좋아요 설정·취소·집계 API

- 저장소: BackEnd
- 작성자: [kkland100](../people/4983bcd26db5.md)
- 생성 시각: 2026-10-11 22:29 KST
- 병합 시각: 2026-10-12 10:56 KST
- 대상 브랜치: `develop`
- 원본: [PR #8](https://github.com/26-2-CapstoneDesign/BackEnd/pull/8)

**왜**: 시험후기 게시글에 로그인 사용자가 좋아요를 등록·취소하고 현재 집계를 받을 API가 필요하다는 요구가 PR 본문에 명시되어 있다. 반복 요청에도 같은 상태를 유지하도록 멱등 처리와 중복 방지가 목적이다.

**무엇을**: PUT·DELETE /api/v1/community/posts/{postId}/likes/me 엔드포인트, 게시글 PESSIMISTIC_WRITE 잠금, community_post_like 조건부 INSERT·DELETE, 현재 COUNT 응답(CommunityPostLikeResponse)을 기존 명령 계층에 추가했다.

**어떻게**: LoginMember로 회원을 식별하고 EXAM_REVIEW 게시글을 잠근 뒤 복합키 존재 여부로 분기해 DML을 실행하고 같은 트랜잭션에서 count를 반환한다. 기존 목록·상세 쿼리는 수정되지 않았다. diff가 일부만 제공되어 Service·Repository 세부 구현은 검증 범위 밖이며, 실제 MySQL 통합 검증은 수행되지 않았다는 기록이 있다.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommandController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/5e211106ff699d835b91229cd635ae294f19483e/youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommandController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/5e211106ff699d835b91229cd635ae294f19483e/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostCommandRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/5e211106ff699d835b91229cd635ae294f19483e/youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostCommandRepository.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostLikeResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/5e211106ff699d835b91229cd635ae294f19483e/youth-guide-api/src/main/java/com/youthguide/api/review/dto/CommunityPostLikeResponse.java)
- [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostLikeServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/5e211106ff699d835b91229cd635ae294f19483e/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostLikeServiceTest.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [10.03 : 좋아요 설정·취소·집계 API](../commits/BE-bd76a862722e8676f9df90600e7c0baf45d21ecc.md)
- [Merge remote-tracking branch 'origin/develop' into feature-10-03-review-like](../commits/BE-5e211106ff699d835b91229cd635ae294f19483e.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
