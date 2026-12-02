# WBS 12.04 시험후기 댓글 작성·조회·수정·삭제

- 기능 ID: `WBS-12-04-REVIEW-COMMENT`

## 저장소별 기능 분석

### BackEnd

시험후기 댓글과 유튜브식 1단계 대댓글, 구조화된 reply 대상, 혼합 삭제, commentCount 및 baseline 0 기준 V1 Flyway migration을 구현하고 자동 테스트를 통과했다. 실제 MySQL migration·FK·잠금 검증은 공용 DB 미접속 원칙에 따라 수행하지 않았다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3d300cc8d9eed28dbced3143e133eede623971d3/youth-guide-api/docs/features/WBS-12-04-REVIEW-COMMENT.md)

## 관련 작업

- [WBS-12-04-REVIEW-COMMENT](../work/AUTO-BE-WBS-12-04-REVIEW-COMMENT.md)

## 기록 문서 변경 커밋

- 2026-10-15 23:37 KST · [kkland100](../people/4983bcd26db5.md) · [12.04 : 시험후기 댓글·대댓글 API](../commits/BE-a03cc5c3f26ba5bff26a3a935f53ed3e01e0d3ae.md)
- 2026-10-17 21:11 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #9 from 26-2-CapstoneDesign/feature-12-04-review-comment](../commits/BE-1b3dd23a85ea80aab0f51113f9148aa169336789.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
