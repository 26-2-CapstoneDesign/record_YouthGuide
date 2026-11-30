# PR #6: feat: 시험후기 작성·수정·버전 충돌 API

- 저장소: BackEnd
- 작성자: [kkland100](../people/4983bcd26db5.md)
- 생성 시각: 2026-10-11 20:04 KST
- 병합 시각: 2026-10-11 23:30 KST
- 대상 브랜치: `develop`
- 원본: [PR #6](https://github.com/26-2-CapstoneDesign/BackEnd/pull/6)

**왜**: PR 본문에 따르면 시험후기 작성·수정 API와 version 기반 동시 수정 충돌 처리(409 VERSION_CONFLICT)가 필요했고, 작업 기록에는 요청 version과 엔티티 version을 명시적으로 비교해 불일치 시 필드 변경을 차단하려는 목적이 나타난다.

**무엇을**: POST /api/v1/community/posts 작성, PUT /api/v1/community/posts/{postId} 수정 API와 version 충돌 처리를 추가했다. 작성자·EXAM_REVIEW는 서버가 설정하며 수정 Service에서 요청 version과 현재 version을 비교한다.

**어떻게**: CommunityPostCommandService.updatePost가 작성자 확인 후 버전이 다르면 updateContent 호출 전에 반환하고, JPA @Version 충돌 예외는 GlobalExceptionHandler에서 409로 변환된다. 단위 테스트는 필드·updatedAt 무변경을 검증하며, 실제 MySQL 동시 경쟁은 검증되지 않았고 일부 diff만 제공되어 컨트롤러 구현 세부는 확인하지 못했다.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9bee96d12dd5d5edbf8a2558e2b9e59e0473a9e3/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommandController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9bee96d12dd5d5edbf8a2558e2b9e59e0473a9e3/youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostCommandController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9bee96d12dd5d5edbf8a2558e2b9e59e0473a9e3/youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java)
- [youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostUpdateServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9bee96d12dd5d5edbf8a2558e2b9e59e0473a9e3/youth-guide-api/src/test/java/com/youthguide/api/review/service/CommunityPostUpdateServiceTest.java)
- [youth-guide-api/docs/features/WBS-09-02-VERSION-CONFLICT.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9bee96d12dd5d5edbf8a2558e2b9e59e0473a9e3/youth-guide-api/docs/features/WBS-09-02-VERSION-CONFLICT.md)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [09.02 : 시험후기 작성 기능](../commits/BE-e4af228cf040ffe4c0695385c1fd6f2435da2ab4.md)
- [09.02 : 시험후기 수정 기능](../commits/BE-91aae3aed998ba9824a028ed879b5c9b794f7039.md)
- [09.02 : 시험후기 버전 충돌 처리](../commits/BE-96fb9e68141fe8c59b0a94266abd95dc929d8109.md)
- [09.02-modify-001 : 시험후기 작성·수정·버전 충돌 API 통합](../commits/BE-e98535c94077a48c7ecb9401ecb1e9d32745b0c4.md)
- [Merge remote-tracking branch 'origin/develop' into feature-09-02-review-write-update](../commits/BE-9bee96d12dd5d5edbf8a2558e2b9e59e0473a9e3.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
