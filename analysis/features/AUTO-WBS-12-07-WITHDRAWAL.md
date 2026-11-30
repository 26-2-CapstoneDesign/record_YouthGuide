# 회원 탈퇴 API (WBS 12.07)

- 기능 ID: `WBS-12-07-WITHDRAWAL`

## 저장소별 기능 분석

### BackEnd

로그인한 회원의 탈퇴(DELETE /api/v1/me)와 비밀번호 없는 소셜 회원의 탈퇴 전 소셜 재인증(POST /api/v1/me/withdrawal/social-reauth)을 구현했다. 탈퇴하면 개인정보·이용 정보를 즉시 지우고 member 행은 자리표시값으로 익명화해 게시글·댓글은 "탈퇴한 회원"으로 남긴다. V19(member.withdrawn_at) 추가. 다른 기기 세션은 다음 요청에서 끊는다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e36dda96b198ed8dc1c08bc09ebd05d2708a150c/youth-guide-api/docs/features/WBS-12-07-WITHDRAWAL.md)

## 관련 작업

- [WBS-12-07-WITHDRAWAL](../work/AUTO-BE-WBS-12-07-WITHDRAWAL.md)

## 기록 문서 변경 커밋

- 2026-11-24 20:32 KST · [eoyan](../people/246b1d12d2ef.md) · [12.07 : 회원 탈퇴 기능 기록·작업 기록 추가](../commits/BE-c7b1e7cda1aed2e4e2e2b38f4d0642a905df4929.md)
- 2026-11-26 11:47 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #75 from 26-2-CapstoneDesign/feature-12-07-withdraw](../commits/BE-9984871cd20e3ccba6049ee1c940d6decbfb5903.md)
- 2026-11-27 03:46 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-12-07-profile-image-age-band](../commits/BE-9899ce2b703ce5c577fea4895c46c85075dca36f.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
