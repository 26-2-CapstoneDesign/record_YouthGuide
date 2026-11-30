# PR #4: feat: 시험후기 목록·검색·상세 조회 API

- 저장소: BackEnd
- 작성자: [kkland100](../people/4983bcd26db5.md)
- 생성 시각: 2026-10-10 20:18 KST
- 병합 시각: 2026-10-11 12:03 KST
- 대상 브랜치: `develop`
- 원본: [PR #4](https://github.com/26-2-CapstoneDesign/BackEnd/pull/4)

**왜**: PR 본문상 목록/검색/상세 조회 API 구현(WBS 09.01)과 게시글 유형 EXAM_REVIEW 내부 고정이 목적이며, page·size 검증은 리뷰 대응 변경으로 보입니다. 리뷰 지적의 구체 원문은 입력에 없어 세부 동기는 근거 부족입니다.

**무엇을**: 목록(page/size, 최신순), 제목·본문·자격증명 검색(LIKE escape), 상세 조회 API와 POST_NOT_FOUND 404 처리를 추가했고, 공개 GET 허용과 page<0·size<1 공통 400 처리(GlobalExceptionHandler, SecurityConfig 변경)가 포함됩니다.

**어떻게**: Controller가 EXAM_REVIEW로 고정된 Service를 호출하고 Repository가 community_post와 연관 테이블을 native JOIN합니다. SecurityConfig에서 시험후기 GET만 공개합니다. 제공된 diff가 일부뿐이라 Repository·Service 세부 로직은 확인 범위 밖입니다.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9d96b80498dce1537ae0241c3ef4ab6cdc87e759/youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java)
- [youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9d96b80498dce1537ae0241c3ef4ab6cdc87e759/youth-guide-api/src/main/java/com/youthguide/api/global/exception/GlobalExceptionHandler.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9d96b80498dce1537ae0241c3ef4ab6cdc87e759/youth-guide-api/src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9d96b80498dce1537ae0241c3ef4ab6cdc87e759/youth-guide-api/src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9d96b80498dce1537ae0241c3ef4ab6cdc87e759/youth-guide-api/src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java)
- [youth-guide-api/src/main/java/com/youthguide/api/review/support/LikePatternEscaper.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9d96b80498dce1537ae0241c3ef4ab6cdc87e759/youth-guide-api/src/main/java/com/youthguide/api/review/support/LikePatternEscaper.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [09.01 : 시험후기 목록·검색·상세 조회 기반 구현](../commits/BE-0a30fd48d499ed096625efc7d584be007652740c.md)
- [Merge branch 'develop' into feature-09-01-review-query # Please enter a commit message to explain why this merge is necessary, # especially if it merges an updated upstream into a topic branch. # # Lines starting with '#' will be ignored, and an empty message aborts # the commit.](../commits/BE-99f503c2a117e81949534b7f3ca0604ae9c2294c.md)
- [Merge branch 'develop' into feature-09-01-review-query](../commits/BE-9471bc2f288e8ce344348ee5b61d8233fa584c78.md)
- [09.01-modify-001 : 시험후기 목록·검색·상세 조회 API](../commits/BE-6b0001dc501529ebe0cce9deb842fb3e6d60d276.md)
- [09.01-modify-002 : 시험후기 조회 API 수정](../commits/BE-6b600d895abe28292091195eec13dbf11d0328ee.md)
- [Merge remote-tracking branch 'origin/develop' into feature-09-01-review-query](../commits/BE-9d96b80498dce1537ae0241c3ef4ab6cdc87e759.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
