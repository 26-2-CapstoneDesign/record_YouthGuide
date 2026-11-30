# 아이디 변경 (CHANGE_ID)

- 기능 ID: `CHANGE_ID`

## 저장소별 기능 분석

### FrontEnd

아이디 변경 화면(ChangeId.jsx·ChangeId.css, 개발 서버 전용 경로 /change-id)을 구현했고 IMPLEMENTING 상태다. 새 아이디가 기존 아이디와 같으면 "기존 아이디와 동일합니다.", 30자를 넘으면 "사용할 수 없는 아이디입니다."를 표시하고 입력은 최대 30자다. 이메일을 입력하고 "인증번호 발송"을 누르면 형식을 검사하며, 인증번호는 mock 값과 비교해 확인한다. 이메일 인증·아이디 변경 API는 명세에 없어 sendVerificationCode·changeLoginId 함수 구조만 있고 요청은 보내지 않는다(API 연결 준비). 완료 클릭 시 아이디 변경 API의 성공 응답(response.ok)이 있을 때만 홈("/")으로 이동하며, 현재는 응답이 없어 "아이디 변경 서버가 아직 연결되지 않았습니다." 안내를 표시하고 이동하지 않는다. 기존 아이디·인증번호는 mock 값이다. 완료 기준 9개가 승인되었고 6개를 충족했다. 아이디 변경 기능 전체는 완료가 아니다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0f46ac1d05b5921427821bfa29d5751749aecfc5/ai_team_docs/docs/features/CHANGE_ID.md)

## 관련 작업

- [change-id-001](../work/AUTO-FE-change-id-001.md)

## 기록 문서 변경 커밋

- 2026-10-10 23:29 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add signup complete and account change screens](../commits/FE-0bfaf51695518709a79f2b950564d2da27a59078.md)
- 2026-10-11 17:15 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #7 from 26-2-CapstoneDesign/jb](../commits/FE-ab21664e453fa28d6d3c31ef5d8af855b2a671d2.md)
- 2026-10-11 17:19 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' of https://github.com/26-2-CapstoneDesign/FrontEnd into ny](../commits/FE-2d4b93bce6c8011bfb6c3b53874ef5a378a442cc.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
