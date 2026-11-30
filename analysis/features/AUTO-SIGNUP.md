# 회원가입 (SIGNUP)

- 기능 ID: `SIGNUP`

## 저장소별 기능 분석

### FrontEnd

회원가입 화면 UI와 프론트엔드 입력 검증은 SignUp.jsx·SignUp.css에 구현했고 IMPLEMENTING 상태다. 사용자 요청으로 아이디 최대 30자, 아이디 중복확인·인증번호 발송 버튼의 입력 여부에 따른 활성 표시, 생년월일 년·월·일 단위 표시, 버튼 클릭 시 이메일 형식 검증을 추가했다. 브라우저에서 비밀번호·약관 동작과 로그인 화면에서의 이동을 확인하고, 사용자가 실제 키보드로 Backspace 삭제 시 버튼 비활성 복귀와 비밀번호 20자 초과 입력 차단을 확인해 완료 기준 21개 중 11개가 충족됐고, 좁은 화면에서 생년월일 연도가 잘리는 문제가 발견됐다. 명세·시안 불일치 항목의 사람 결정과 일부 확인이 남아 있다. 가입 처리는 API 명세 MEM-01의 제안값(POST /api/v1/members, loginName·nickname·email·password)으로 요청 코드를 추가했다(IMPLEMENTING, member-auth-api-001). 다만 회원가입 버튼이 중복 확인·이메일 인증 완료를 요구하고 해당 API가 없어 화면에서 요청을 보낼 수 없고, 백엔드 미구축으로 실제 통신은 현재 검증 불가다. 중복 확인·이메일 인증 API 연동과 백엔드 주소·proxy·환경변수 방식은 백엔드 구축 후 결정하도록 보류했다(NOT_STARTED). 2026-10-08 사용자 요청으로 회원가입 완료 화면(SignUpComplete.jsx·SignUpComplete.css, /signup/complete)을 추가하고, MEM-01 응답이 response.ok일 때의 이동 경로를 /login에서 완료 화면으로 바꿨다(signup-complete-001, 프론트엔드 화면·이동만 추가). 완료 화면의 "로그인 화면으로 이동" 버튼은 /login으로 이동한다. 실제 성공·실패 응답에 따른 이동은 같은 이유로 현재 검증 불가이며, SIGNUP-AC-19 문구와의 관계는 사람 확인 대기다. 회원가입 기능 전체는 완료가 아니다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `PR_REVIEW`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0f46ac1d05b5921427821bfa29d5751749aecfc5/ai_team_docs/docs/features/SIGNUP.md)

## 관련 작업

- [signup-complete-001](../work/AUTO-FE-signup-complete-001.md)
- [signup-feature-001](../work/AUTO-FE-signup-feature-001.md)
- [signup-password-hint-001](../work/AUTO-FE-signup-password-hint-001.md)

## 기록 문서 변경 커밋

- 2026-10-01 16:23 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: implement signup UI and link from login](../commits/FE-ff75c557a4c0c7f8c8de574ad819e654b00bb124.md)
- 2026-10-01 16:26 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [docs: update signup integration status](../commits/FE-b8a6a966a84cbebc431ddcd477ff41e4dfe5d012.md)
- 2026-10-02 02:17 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add login and signup API requests](../commits/FE-cbfaa92d2580c241199e8f7c0026439bb6a6299d.md)
- 2026-10-02 02:25 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [docs: sync login and signup integration status to PR_REVIEW](../commits/FE-5af6b8972b77d3db2ab863b2e14ed5975d1d3ded.md)
- 2026-10-10 22:36 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #4 from 26-2-CapstoneDesign/jb](../commits/FE-cdb933992fe4da972872931cab937b6294ed1241.md)
- 2026-10-10 23:29 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add signup complete and account change screens](../commits/FE-0bfaf51695518709a79f2b950564d2da27a59078.md)
- 2026-10-11 17:15 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #7 from 26-2-CapstoneDesign/jb](../commits/FE-ab21664e453fa28d6d3c31ef5d8af855b2a671d2.md)
- 2026-10-11 17:19 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' of https://github.com/26-2-CapstoneDesign/FrontEnd into ny](../commits/FE-2d4b93bce6c8011bfb6c3b53874ef5a378a442cc.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
