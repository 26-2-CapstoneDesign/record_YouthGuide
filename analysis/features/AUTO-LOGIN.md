# 로그인 (LOGIN)

- 기능 ID: `LOGIN`

## 저장소별 기능 분석

### FrontEnd

로그인 UI는 UI 코드 구현을 마쳤고 브라우저 검증을 기다리고 있어 IMPLEMENTING 상태다. 사용자 요청으로 로그인 버튼 옆에 회원가입 버튼(테두리형)을 두고, 클릭 시 /signup으로 이동하도록 구현했으며 이동은 브라우저에서 확인했다. 입력 반영·비밀번호 가림·메시지 영역 표시는 도구로 확인해 완료 기준 13개 중 8개가 충족됐고, 체크박스·hover·좁은 화면·21자 입력은 미확인이다. 로그인 API 연동은 API 명세 AUTH-01의 제안값(POST /api/v1/auth/login, loginName·password)으로 요청과 HTTP 상태 코드별 문구 표시를 구현했다(IMPLEMENTING, member-auth-api-001). 백엔드 미구축으로 실제 서버 응답은 현재 검증 불가이고, 백엔드 주소·proxy·환경변수 방식과 성공 응답·인증 전달 방식은 백엔드 구축 후 결정하도록 보류했다. 인증 정보 저장·로그인 후 이동은 구현하지 않았다. 2026-10-09 사용자 요청으로 아이디 찾기 버튼은 /find-id(find-id-001), 비밀번호 찾기 버튼은 /find-password(find-password-001)로 이동한다. LOGIN-AC-06은 비밀번호 찾기 이동 추가로 UNVERIFIED다. 충족 수는 7이다. 로그인 기능 전체는 완료가 아니다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `PR_REVIEW`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/f9a3c3299fd86bb3043483f6df4aa69dc1a9dce3/ai_team_docs/docs/features/LOGIN.md)

## 관련 작업

- [login-feature-001](../work/AUTO-FE-login-feature-001.md)

## 기록 문서 변경 커밋

- 2026-09-30 22:58 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: implement login UI](../commits/FE-b5e423a0787352a0a93edddc5606b117664ec44b.md)
- 2026-09-30 23:08 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #3 from 26-2-CapstoneDesign/jb](../commits/FE-95bf65f6a2ccf79a2cb9cc3a59a8a2b546d4a0c8.md)
- 2026-10-01 16:23 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: implement signup UI and link from login](../commits/FE-ff75c557a4c0c7f8c8de574ad819e654b00bb124.md)
- 2026-10-02 02:17 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add login and signup API requests](../commits/FE-cbfaa92d2580c241199e8f7c0026439bb6a6299d.md)
- 2026-10-02 02:25 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [docs: sync login and signup integration status to PR_REVIEW](../commits/FE-5af6b8972b77d3db2ab863b2e14ed5975d1d3ded.md)
- 2026-10-10 22:36 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #4 from 26-2-CapstoneDesign/jb](../commits/FE-cdb933992fe4da972872931cab937b6294ed1241.md)
- 2026-10-10 23:27 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add id and password recovery screens without unspecified API calls](../commits/FE-2f3a78601b7698d778341f10d6320902f8f05592.md)
- 2026-10-11 17:15 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #7 from 26-2-CapstoneDesign/jb](../commits/FE-ab21664e453fa28d6d3c31ef5d8af855b2a671d2.md)
- 2026-10-11 17:19 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' of https://github.com/26-2-CapstoneDesign/FrontEnd into ny](../commits/FE-2d4b93bce6c8011bfb6c3b53874ef5a378a442cc.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
