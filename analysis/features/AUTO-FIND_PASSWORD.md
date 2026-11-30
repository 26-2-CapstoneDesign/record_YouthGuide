# 비밀번호 찾기 (FIND_PASSWORD)

- 기능 ID: `FIND_PASSWORD`

## 저장소별 기능 분석

### FrontEnd

비밀번호 찾기 화면(/find-password)과 완료 화면(/find-password/complete)은 IMPLEMENTING이다. 이름 일치·가입 확인·인증번호 발송·인증번호 검증·비밀번호 재설정은 저장소와 기존 명세(MEM-01·AUTH-01)에 계약이 없어 요청을 보내지 않는다. 호출 함수는 null을 반환하고, 요청 중 중복 호출 방지와 통신 예외 처리만 두었다. response.ok일 때만 완료 화면으로 이동하며 현재는 그 응답이 없다. 완료 기준은 승인 전이라 진행도는 비어 있다. 기능 전체는 완료가 아니다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/f9a3c3299fd86bb3043483f6df4aa69dc1a9dce3/ai_team_docs/docs/features/FIND_PASSWORD.md)

## 관련 작업

- [find-password-001](../work/AUTO-FE-find-password-001.md)

## 기록 문서 변경 커밋

- 2026-10-10 23:27 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add id and password recovery screens without unspecified API calls](../commits/FE-2f3a78601b7698d778341f10d6320902f8f05592.md)
- 2026-10-11 17:15 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #7 from 26-2-CapstoneDesign/jb](../commits/FE-ab21664e453fa28d6d3c31ef5d8af855b2a671d2.md)
- 2026-10-11 17:19 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' of https://github.com/26-2-CapstoneDesign/FrontEnd into ny](../commits/FE-2d4b93bce6c8011bfb6c3b53874ef5a378a442cc.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
