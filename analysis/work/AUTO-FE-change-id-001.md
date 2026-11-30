# 아이디 변경 화면 구현 (mock 데이터, API 미연동)

- 저장소: FrontEnd
- 작업 ID: `change-id-001`
- 원본 기록 시각: 2026-10-06T04:59:20Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- 관련 기능: [CHANGE_ID](../features/AUTO-CHANGE_ID.md)

## 작업 분석

아이디 변경 화면을 ChangeId.jsx·ChangeId.css로 구현했고(개발 서버 전용 /change-id), 기능 CHANGE_ID로 등록했다(E006). 2026-10-06T04:57Z 사용자 요청으로 완료 시 changeLoginId의 성공 응답(response.ok)이 있을 때만 홈으로 이동하도록 바꿨고(E008), 응답이 없으면 "아이디 변경 서버가 아직 연결되지 않았습니다." 안내와 함께 경로를 유지하는 것을 브라우저에서 확인했다(E009). 같은 요청으로 CHANGE_ID-AC-01~09가 승인되어 진행도는 6/9다. 이메일 인증·아이디 변경 API는 명세에 없어 함수 구조만 있고(API 연결 준비), 기존 아이디·인증번호는 mock 값이다. 문구 판단이 사람 결정 대기라 IMPLEMENTING / WAITING_APPROVAL로 둔다.

## 원본 작업 기록

- 2026-10-06T04:59:20Z · [아이디 변경 화면 구현 (mock 데이터, API 미연동)](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/0f46ac1d05b5921427821bfa29d5751749aecfc5/ai_team_docs/docs/worklogs/change-id-001__jb__20261005T103215Z.md)

## 기록 문서 변경 커밋

- 2026-10-10 23:29 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add signup complete and account change screens](../commits/FE-0bfaf51695518709a79f2b950564d2da27a59078.md)
- 2026-10-11 17:15 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #7 from 26-2-CapstoneDesign/jb](../commits/FE-ab21664e453fa28d6d3c31ef5d8af855b2a671d2.md)
- 2026-10-11 17:19 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' of https://github.com/26-2-CapstoneDesign/FrontEnd into ny](../commits/FE-2d4b93bce6c8011bfb6c3b53874ef5a378a442cc.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
