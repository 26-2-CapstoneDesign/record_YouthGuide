# WBS 09.01 시험후기 목록·검색·상세 조회

- 기능 ID: `WBS-09-01-REVIEW-QUERY`

## 저장소별 기능 분석

### BackEnd

시험후기 목록·검색·상세 GET은 비로그인 사용자에게 공개하며, 상세 응답은 로그인 사용자의 좋아요 여부 liked를 함께 반환한다. post_kind는 EXAM_REVIEW로 내부 고정하며 잘못된 page와 size는 공통 INVALID_INPUT 400으로 처리한다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/de41e6c9345f9738be56a78abe7d219b031e0500/youth-guide-api/docs/features/WBS-09-01-REVIEW-QUERY.md)

문서화된 코드 연결:

- src/main/java/com/youthguide/api/global/config/SecurityConfig.java → src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java
- src/main/java/com/youthguide/api/review/controller/CommunityPostQueryController.java → src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java
- src/main/java/com/youthguide/api/review/service/CommunityPostQueryService.java → src/main/java/com/youthguide/api/review/repository/CommunityPostQueryRepository.java

## 관련 작업

- [WBS-09-01-PR-REVIEW](../work/AUTO-BE-WBS-09-01-PR-REVIEW.md)
- [WBS-09-01-PUBLIC-QUERY](../work/AUTO-BE-WBS-09-01-PUBLIC-QUERY.md)
- [WBS-09-01-REVIEW-QUERY](../work/AUTO-BE-WBS-09-01-REVIEW-QUERY.md)

## 기록 문서 변경 커밋

- 2026-10-10 19:51 KST · [kkland100](../people/4983bcd26db5.md) · [09.01-modify-001 : 시험후기 목록·검색·상세 조회 API](../commits/BE-6b0001dc501529ebe0cce9deb842fb3e6d60d276.md)
- 2026-10-11 01:27 KST · [kkland100](../people/4983bcd26db5.md) · [09.01-modify-002 : 시험후기 조회 API 수정](../commits/BE-6b600d895abe28292091195eec13dbf11d0328ee.md)
- 2026-10-11 12:03 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #4 from 26-2-CapstoneDesign/feature-09-01-review-query](../commits/BE-1acc8257fef448dd1d32ed71d24daebc5e4e5bdd.md)
- 2026-10-11 12:30 KST · [kkland100](../people/4983bcd26db5.md) · [Merge remote-tracking branch 'origin/develop' into feature-09-02-review-write-update](../commits/BE-9bee96d12dd5d5edbf8a2558e2b9e59e0473a9e3.md)
- 2026-10-11 20:26 KST · [kkland100](../people/4983bcd26db5.md) · [Merge remote-tracking branch 'origin/develop' into feature-09-03-review-delete](../commits/BE-d8132f4eaba2bb7473757fa4f528358b77ddb035.md)
- 2026-10-21 01:33 KST · [kkland100](../people/4983bcd26db5.md) · [09.01-modify-001 : 시험후기 상세 응답 liked 필드 추가](../commits/BE-dd6233b210a0379bf32c92f7c1cc9fdd1a6d8c5d.md)
- 2026-11-02 01:29 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #13 from 26-2-CapstoneDesign/feature-09-01-modify-001-liked](../commits/BE-bddea2f13911d17c086b2c3d68870899cf304d0b.md)
- 2026-11-02 04:52 KST · [kkland100](../people/4983bcd26db5.md) · [Merge remote-tracking branch 'origin/develop' into feature-review-profanity-filter](../commits/BE-522f780c1db16046f7c70e2402d9b8667473147d.md)
- 2026-11-05 09:23 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-04-home-upcoming-schedule](../commits/BE-c67162fe44d1f97f2b244ddd74282b6440d798e6.md)
- 2026-11-07 04:44 KST · [upbit123](../people/e18eadd07160.md) · [merge: develop을 jh에 반영 (금칙어 필터·이용 제한 가드 병합)](../commits/BE-125a46d940510e9a5467e118102eb51202796eed.md)
- 2026-11-07 21:30 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-05-02-ncs-query](../commits/BE-ff83f10bc12d80767bbcfadb4246599bd355b80e.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
