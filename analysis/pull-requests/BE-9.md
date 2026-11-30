# PR #9: feat: 시험후기 댓글·대댓글 API

- 저장소: BackEnd
- 작성자: [kkland100](../people/4983bcd26db5.md)
- 생성 시각: 2026-10-15 23:43 KST
- 병합 시각: 2026-10-17 21:11 KST
- 대상 브랜치: `develop`
- 원본: [PR #9](https://github.com/26-2-CapstoneDesign/BackEnd/pull/9)

**왜**: 시험후기 게시글에 댓글과 1단계 대댓글을 달 수 있도록 하고, 댓글 수를 게시글 응답에 노출하기 위한 목적이다. 요구 정책(255자 제한, 비로그인 조회, 본인 권한, 삭제 정책)이 PR 본문에 명시되어 있다.

**무엇을**: 댓글 조회·작성·대댓글 작성·수정·삭제 API와 CommunityPostComment 엔티티, 최상위 기준 페이징 및 대댓글 일괄 조회, commentCount 집계, 게시글 삭제 시 댓글 정리, V1 Flyway migration을 추가했다. 대댓글은 root 아래 1단계로 평탄화해 저장한다.

**어떻게**: CommunityPostCommentCommandService가 EXAM_REVIEW 게시글을 잠그고 대상 댓글을 검증해 parent_comment_id를 root로, reply_to_comment_id를 실제 대상으로 저장한다. 수정·삭제는 @Version과 요청 version을 함께 확인하며, 삭제는 자식 대댓글 유무에 따라 물리 삭제 또는 tombstone 처리한다. 실제 MySQL 적용과 FK·잠금 동작은 diff만으로 확인할 수 없어 미검증이다. 제공된 diff가 일부이므로 Controller·Repository 세부 구현은 한계가 있다.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentCommandService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentQueryService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/domain/CommunityPostComment.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae/youth-guide-api/src/main/java/com/youthguide/api/review/domain/CommunityPostComment.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommentController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae/youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommentController.java)
- [youth-guide-api/src/main/resources/db/migration/V1__create_community_post_comment.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae/youth-guide-api/src/main/resources/db/migration/V1__create_community_post_comment.sql)
- [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostCommentQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae/youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostCommentQueryRepository.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [12.04 : 시험후기 댓글·대댓글 API](../commits/BE-a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
