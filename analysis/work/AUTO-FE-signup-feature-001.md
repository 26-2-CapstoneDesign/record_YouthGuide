# 회원가입 화면 UI·입력 검증 구현 (백엔드 미연결)

- 저장소: FrontEnd
- 작업 ID: `signup-feature-001`
- 원본 기록 시각: 2026-10-01T17:21:59Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `PR_REVIEW`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- 관련 기능: [SIGNUP](../features/AUTO-SIGNUP.md)

## 작업 분석

회원가입 화면 UI와 프론트엔드 입력 검증을 SignUp.jsx·SignUp.css에 구현했다(아이디 최대 30자, 아이디 중복확인 버튼 활성 표시, 생년월일 년·월·일 단위 포함, 이메일 관련 변경은 signup-email-validation-001). 브라우저에서 비밀번호 가림·규칙 위반 표시·확인 불일치 문구, 약관 동작, 버튼 활성 변화, 로그인 화면에서의 이동을 확인하고, 사용자가 실제 키보드로 Backspace 삭제 시 버튼 비활성 복귀와 비밀번호 20자 초과 입력 차단을 확인해 완료 기준 21개 중 11개가 충족됐다. 좁은 화면에서 생년월일 연도가 잘리는 문제가 있고, 중복 확인·이메일 인증·가입 처리는 API가 없어 서버 미연결 안내만 표시한다. 명세·시안 불일치와 잘림 해결 방식 등 사람 결정이 필요해 구현 상태는 IMPLEMENTING, 작업 상태는 WAITING_APPROVAL이다. 코드 변경은 커밋 ff75c55로 origin/jb에 push되어 integration_status는 BRANCH_ONLY다(develop 미병합).

## 원본 작업 기록

- 2026-10-01T17:21:59Z · [회원가입 화면 UI·입력 검증 구현 (백엔드 미연결)](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0f46ac1d05b5921427821bfa29d5751749aecfc5/ai_team_docs/docs/worklogs/signup-feature-001__jb__20261001T045008Z.md)

## 기록 문서 변경 커밋

- 2026-10-01 16:23 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: implement signup UI and link from login](../commits/FE-ff75c557a4c0c7f8c8de574ad819e654b00bb124.md)
- 2026-10-01 16:26 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [docs: update signup integration status](../commits/FE-b8a6a966a84cbebc431ddcd477ff41e4dfe5d012.md)
- 2026-10-02 02:25 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [docs: sync login and signup integration status to PR_REVIEW](../commits/FE-5af6b8972b77d3db2ab863b2e14ed5975d1d3ded.md)
- 2026-10-10 22:36 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #4 from 26-2-CapstoneDesign/jb](../commits/FE-cdb933992fe4da972872931cab937b6294ed1241.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
