# WBS 09.02 시험후기 작성·수정·버전 충돌 API

- 기능 ID: `WBS-09-02-VERSION-CONFLICT`

## 저장소별 기능 분석

### BackEnd

LoginMember와 EXAM_REVIEW를 내부 적용한 시험후기 작성·수정 API를 구현했다. Certificate 존재, 작성자, 요청 version과 JPA @Version 충돌을 공통 오류 계약으로 처리한다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_APPLICABLE`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e36dda96b198ed8dc1c08bc09ebd05d2708a150c/youth-guide-api/docs/features/WBS-09-02-VERSION-CONFLICT.md)

문서화된 코드 연결:

- src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java → src/main/java/com/youthguide/api/review/domain/CommunityPost.java
- src/main/java/com/youthguide/api/review/controller/CommunityPostCommandController.java → src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java
- src/main/java/com/youthguide/api/review/service/CommunityPostCommandService.java → src/main/java/com/youthguide/api/certificate/repository/CertificateRepository.java

## 관련 작업

- [WBS-09-02-REVIEW-WRITE-UPDATE](../work/AUTO-BE-WBS-09-02-REVIEW-WRITE-UPDATE.md)

## 기록 문서 변경 커밋

- 2026-10-10 03:22 KST · [kkland100](../people/4983bcd26db5.md) · [09.02 : 시험후기 버전 충돌 처리](../commits/BE-96fb9e68141fe8c59b0a94266abd95dc929d8109.md)
- 2026-10-10 21:09 KST · [kkland100](../people/4983bcd26db5.md) · [09.02-modify-001 : 시험후기 작성·수정·버전 충돌 API 통합](../commits/BE-e98535c94077a48c7ecb9401ecb1e9d32745b0c4.md)
- 2026-10-11 23:30 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #6 from 26-2-CapstoneDesign/feature-09-02-review-write-update](../commits/BE-034dc2de20f35aea4fb9b0e55af6fd1bcd112110.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
