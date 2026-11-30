# 13.15 : 이용 제한 중 게시글·댓글·대댓글 작성 차단 (CommunityWriteGuard)

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-07 03:20 KST (`2026-11-07T03:20:02+09:00`)
- 커밋 시각: 2026-11-07 03:20 KST (`2026-11-07T03:20:02+09:00`)
- 커미터: upbit123
- 원본: [커밋 `3dce56c9ecfdd1adba8b18eed6e65405a63f12d4`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4)

## 변경 파일

- `A` [youth-guide-api/src/main/java/com/youthguide/api/admin/service/CommunityWriteGuard.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/main/java/com/youthguide/api/admin/service/CommunityWriteGuard.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentCommandService.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/admin/service/CommunityWriteGuardTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/test/java/com/youthguide/api/admin/service/CommunityWriteGuardTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommandServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommandServiceTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommentCommandServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommentCommandServiceTest.java)
- `M` [youth-guide-api/tasks/todo.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/tasks/todo.md)

**왜**: 동기 근거 부족. 다만 커밋 제목과 todo.md의 T5 항목에 이용 제한 중 게시글·댓글 작성 차단이 목적으로 명시되어 있음.

**무엇을**: CommunityWriteGuard 신설로 유효한 COMMUNITY_WRITE 제한 시 403을 반환하고, createPost·createComment·createReply 진입부에서 check를 호출하도록 연결. 수정·삭제·좋아요·신고 경로는 변경 없음.

**어떻게**: guard는 MemberRestrictionRepository.existsActive와 Clock을 사용해 판정. 세 작성 진입점 첫 줄에서 호출되어 금칙어 필터 이전에 차단. 단위 테스트에 차단 케이스와 수정·삭제 시 guard 미호출 검증 추가. diff 전체 제공되어 한계 없음.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/admin/service/CommunityWriteGuard.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/main/java/com/youthguide/api/admin/service/CommunityWriteGuard.java), [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java), [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommentCommandService.java), [youth-guide-api/src/test/java/com/youthguide/api/admin/service/CommunityWriteGuardTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/test/java/com/youthguide/api/admin/service/CommunityWriteGuardTest.java), [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommandServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommandServiceTest.java), [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommentCommandServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3dce56c9ecfdd1adba8b18eed6e65405a63f12d4/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostCommentCommandServiceTest.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
