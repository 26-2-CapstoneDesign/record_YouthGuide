# WBS 12.07 회원 탈퇴 API 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-12-07-WITHDRAWAL`
- 원본 기록 시각: 2026-11-24T11:30:00Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- 관련 기능: [WBS-12-07-WITHDRAWAL](../features/AUTO-WBS-12-07-WITHDRAWAL.md)

## 작업 분석

회원 탈퇴(DELETE /api/v1/me)와 소셜 회원의 탈퇴 전 소셜 재인증, V19(member.withdrawn_at), 다른 기기 세션 끊기를 구현하고 단위 테스트를 추가했다. 작업 환경에서 소셜 의존성을 빼고 컴파일·단위 테스트 733개를 통과시켰고, SecurityConfig 슬라이스 테스트와 MySQL 테스트는 사용자 환경 실행이 필요하다.

## 원본 작업 기록

- 2026-11-24T11:30:00Z · [WBS 12.07 회원 탈퇴 API 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/worklogs/WBS-12-07-WITHDRAWAL__claude__20261124T113000Z.md)

## 기록 문서 변경 커밋

- 2026-11-24 20:32 KST · [eoyan](../people/246b1d12d2ef.md) · [12.07 : 회원 탈퇴 기능 기록·작업 기록 추가](../commits/BE-c7b1e7cda1aed2e4e2e2b38f4d0642a905df4929.md)
- 2026-11-26 11:47 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #75 from 26-2-CapstoneDesign/feature-12-07-withdraw](../commits/BE-9984871cd20e3ccba6049ee1c940d6decbfb5903.md)
- 2026-11-27 03:46 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-12-07-profile-image-age-band](../commits/BE-9899ce2b703ce5c577fea4895c46c85075dca36f.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
