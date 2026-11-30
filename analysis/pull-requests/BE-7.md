# PR #7: feat: 시험후기 게시글 삭제·연관 데이터 처리 API

- 저장소: BackEnd
- 작성자: [kkland100](../people/4983bcd26db5.md)
- 생성 시각: 2026-10-11 21:39 KST
- 병합 시각: 2026-10-12 10:44 KST
- 대상 브랜치: `develop`
- 원본: [PR #7](https://github.com/26-2-CapstoneDesign/BackEnd/pull/7)

**왜**: 시험후기 게시글 삭제 기능과 연관 데이터(좋아요·조회수 metric·신고) 정리를 위해 작성자 본인 확인 및 version 충돌 방지가 필요하다는 목적이 PR 본문에 명시되어 있다.

**무엇을**: DELETE /api/v1/community/posts/{postId} API, 작성자 검증, X-Expected-Post-Version 헤더 검증, 연관 행 선삭제 후 게시글 삭제, 공통 오류 매핑(400/403/404/409)을 구현했다. 기여는 Controller·Service·Repository와 GlobalExceptionHandler, 관련 테스트 및 문서 갱신이다.

**어떻게**: 잠금 조회 후 작성자·version을 검증하고 like→metric→report→post 순서로 삭제하며 @Transactional 경계에서 처리한다. diff가 일부만 제공되어 Service·Repository 본문과 실제 DB 동작은 확인하지 못했고, 실제 MySQL 삭제·롤백은 검증되지 않았다.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommandController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/297de28f26afa5dc28118a2b5f22dad79a954dda/youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommandController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/297de28f26afa5dc28118a2b5f22dad79a954dda/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostCommandRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/297de28f26afa5dc28118a2b5f22dad79a954dda/youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostCommandRepository.java)
- [youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/297de28f26afa5dc28118a2b5f22dad79a954dda/youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java)
- [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostDeleteServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/297de28f26afa5dc28118a2b5f22dad79a954dda/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostDeleteServiceTest.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [09.03-modify-001 : 시험후기 게시글 삭제·연관 데이터 처리 API](../commits/BE-a09cd0308b51e294a7ef666de2290c75e1082a28.md)
- [merge : 최신 develop 반영](../commits/BE-17603000f30d86555572ae977b36a6c281e6dab3.md)
- [Merge remote-tracking branch 'origin/develop' into feature-09-03-review-delete](../commits/BE-d8132f4eaba2bb7473757fa4f528358b77ddb035.md)
- [Merge remote-tracking branch 'origin/develop' into feature-09-03-review-delete](../commits/BE-297de28f26afa5dc28118a2b5f22dad79a954dda.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
