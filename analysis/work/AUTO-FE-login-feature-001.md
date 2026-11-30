# 로그인 화면 UI 구현 (백엔드 미연결)

- 저장소: FrontEnd
- 작업 ID: `login-feature-001`
- 원본 기록 시각: 2026-10-01T07:07:33Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `BLOCKED`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- 관련 기능: [LOGIN](../features/AUTO-LOGIN.md)

## 작업 분석

로그인 UI 코드를 Login.jsx·Login.css에 구현했고(비밀번호 최대 20자 포함), 로그인·회원가입 버튼 2개 구성과 회원가입 버튼 테두리형 스타일을 적용했으며, 회원가입 버튼 클릭 시 /signup으로 이동하도록 Login.jsx에 useNavigate를 추가했다. 린트·빌드·기본 화면 표시와 회원가입 버튼 클릭 이동(E029)은 확인했으나 로그인 입력·클릭·좁은 화면 검증은 남아 있어 구현 상태는 IMPLEMENTING, 작업 상태는 BLOCKED다. 로그인 API 연동은 착수하지 않았고, 회원가입 버튼과 이동은 기능 파일 LOGIN.md에 반영했다(완료 기준은 불변). 이전 로그인 UI 커밋(b5e423a)은 PR #3으로 develop에 병합됐으나 회원가입 이동 변경은 커밋되지 않았다.

## 원본 작업 기록

- 2026-10-01T07:07:33Z · [로그인 화면 UI 구현 (백엔드 미연결)](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/9b912c79da62dbc777717d23493900b0afbad247/ai_team_docs/docs/worklogs/login-feature-001__jb__20260930T121505Z.md)

## 기록 문서 변경 커밋

- 2026-09-30 22:58 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: implement login UI](../commits/FE-b5e423a0787352a0a93edddc5606b117664ec44b.md)
- 2026-09-30 23:08 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #3 from 26-2-CapstoneDesign/jb](../commits/FE-95bf65f6a2ccf79a2cb9cc3a59a8a2b546d4a0c8.md)
- 2026-10-01 16:23 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: implement signup UI and link from login](../commits/FE-ff75c557a4c0c7f8c8de574ad819e654b00bb124.md)
- 2026-10-10 22:36 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #4 from 26-2-CapstoneDesign/jb](../commits/FE-cdb933992fe4da972872931cab937b6294ed1241.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
