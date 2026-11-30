# 비밀번호 변경 (CHANGE_PASSWORD)

- 기능 ID: `CHANGE_PASSWORD`

## 저장소별 기능 분석

### FrontEnd

비밀번호 변경 화면(ChangePassword.jsx·ChangePassword.css, 개발 서버 전용 경로 /change-password)을 구현했고 IMPLEMENTING 상태다. 새 비밀번호 형식(8~20자, 영문·숫자·특수문자) 검증, 새 비밀번호 확인 불일치 문구, 오류 입력창 빨간 테두리, 완료 클릭 시 검증을 브라우저에서 확인했다. 현재 비밀번호의 실제 일치 여부는 백엔드 판단이며, 비밀번호 변경 API가 명세에 없어 changePassword 함수 구조만 있고 요청은 보내지 않는다(API 연결 준비). API 성공 시에만 홈("/")으로 이동하는 구조이며, 현재는 이동하지 않고 서버 미연결 안내를 표시한다. 완료 기준 9개가 승인되었고 6개를 충족했다. 비밀번호 변경 기능 전체는 완료가 아니다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/9b912c79da62dbc777717d23493900b0afbad247/ai_team_docs/docs/features/CHANGE_PASSWORD.md)

## 관련 작업

- [change-password-001](../work/AUTO-FE-change-password-001.md)

## 기록 문서 변경 커밋

- 2026-10-10 23:29 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add signup complete and account change screens](../commits/FE-0bfaf51695518709a79f2b950564d2da27a59078.md)
- 2026-10-11 17:15 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #7 from 26-2-CapstoneDesign/jb](../commits/FE-ab21664e453fa28d6d3c31ef5d8af855b2a671d2.md)
- 2026-10-11 17:19 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' of https://github.com/26-2-CapstoneDesign/FrontEnd into ny](../commits/FE-2d4b93bce6c8011bfb6c3b53874ef5a378a442cc.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
