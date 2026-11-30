# 아이디와 비밀번호 변경 API 연결

- 저장소: FrontEnd
- 작업 ID: `account-change-api-001`
- 원본 기록 시각: 2026-11-19T12:15:00Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `IN_REVIEW`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

아이디 변경과 비밀번호 변경 화면을 PUT /api/v1/me/login-name, PUT /api/v1/me/password에 연결했다. 아이디 변경의 이메일 인증 UI는 제거하고 현재 비밀번호를 받는다. 성공 시 로그아웃하지 않는다. 로컬 백엔드가 없어 200과 204는 확인하지 못했다.

## 원본 작업 기록

- 2026-11-19T12:15:00Z · [아이디와 비밀번호 변경 API 연결](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/f9a3c3299fd86bb3043483f6df4aa69dc1a9dce3/ai_team_docs/docs/worklogs/account-change-api-001__cursor-agent__20261119T121500Z.md)

## 기록 문서 변경 커밋

- 2026-11-21 00:30 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: 아이디·비밀번호·닉네임 변경과 계정 찾기를 실제 API에 연결한다.](../commits/FE-e76d523577bedd24eace9a1b573ab30fb615222f.md)
- 2026-11-30 20:10 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #51 from 26-2-CapstoneDesign/jbjb](../commits/FE-9b912c79da62dbc777717d23493900b0afbad247.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
