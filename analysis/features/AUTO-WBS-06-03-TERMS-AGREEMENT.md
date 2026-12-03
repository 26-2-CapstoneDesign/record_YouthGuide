# 약관 동의 저장 (WBS 06.03)

- 기능 ID: `WBS-06-03-TERMS-AGREEMENT`

## 저장소별 기능 분석

### BackEnd

약관 문서를 버전별로 DB(terms_document)에 두고, 가입(일반·소셜) 때 동의한 약관 버전과 동의 시각을 member_terms_agreement 에 저장한다. GET /api/v1/terms/current 로 지금 시행 중인 약관을 로그인 없이 내려준다. 필수 약관이 빠지면 가입을 거절한다. 탈퇴하면 동의 기록을 지운다. 약관 본문(v1) 데이터는 약관 확정 후 별도 마이그레이션으로 넣는다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/features/WBS-06-03-TERMS-AGREEMENT.md)

## 관련 작업

- [WBS-06-03-TERMS-AGREEMENT](../work/AUTO-BE-WBS-06-03-TERMS-AGREEMENT.md)

## 기록 문서 변경 커밋

- 2026-11-29 22:48 KST · [kkland100](../people/4983bcd26db5.md) · [06.03 : 약관 동의 저장 API 추가 (V21)](../commits/BE-f246d230fac7525cbdc751840a247437915d675e.md)
- 2026-12-04 01:48 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #80 from 26-2-CapstoneDesign/feature-06-03-terms-agreement](../commits/BE-d9ba8dfff9ae365f9d25dd8561c76364cccde3e7.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
