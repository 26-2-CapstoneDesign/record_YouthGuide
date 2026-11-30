# 작성자 숨김 게시글 조회 및 관리자 숨김 사유 안내 (WBS 07.05)

- 기능 ID: `WBS-07-05-HIDDEN-POSTS`

## 저장소별 기능 분석

### BackEnd

작성자 본인이 마이페이지에서 관리자가 숨긴 자신의 게시글 목록·상세 본문·관리자 숨김 사유를 확인하는 API를 구현했다. 단위·WebMvc·로컬 MySQL(롤백) 통합 테스트를 통과했고 커밋·PR·사람 검토는 남아 있다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ba3adce88c5049c8b541b6dfc6e438fb2212b5d/youth-guide-api/docs/features/WBS-07-05-HIDDEN-POSTS.md)

문서화된 코드 연결:

- MyCommunityPostQueryController → CommunityPostQueryRepository

## 관련 작업

- [WBS-07-05-HIDDEN-POSTS](../work/AUTO-BE-WBS-07-05-HIDDEN-POSTS.md)

## 기록 문서 변경 커밋

- 2026-11-09 23:37 KST · [kkland100](../people/4983bcd26db5.md) · [07.05-modify-001 : 숨김 게시글 작성자 조회 및 관리자 숨김 사유 안내](../commits/BE-85169f25792aa41100c3adad194626b1ab9aade7.md)
- 2026-11-12 02:52 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #54 from 26-2-CapstoneDesign/feature-WBS-07-05-hidden-posts](../commits/BE-826642d1089271feb5643af0e7706eda680c84e0.md)
- 2026-11-12 02:58 KST · [kkland100](../people/4983bcd26db5.md) · [Merge branch 'develop' into test/07-05-07-06-mypage-mysql-integration](../commits/BE-b9bdb095dbda68a4be23aea2d96b1e923cc5fbfc.md)
- 2026-11-12 03:05 KST · [kkland100](../people/4983bcd26db5.md) · [Merge branch 'develop' into feature-13-06-mypage-inquiry](../commits/BE-da5a2007713d37a4b792d4fb665ec5fbbd479207.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
