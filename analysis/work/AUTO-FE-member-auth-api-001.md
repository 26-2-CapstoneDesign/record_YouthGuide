# 로그인·회원가입 화면 API 요청 연결 (MEM-01·AUTH-01, 백엔드 NOT_IMPLEMENTED)

- 저장소: FrontEnd
- 작업 ID: `member-auth-api-001`
- 원본 기록 시각: 2026-10-01T17:21:59Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `BLOCKED`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `PR_REVIEW`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

Login.jsx에 빈 값 검사와 AUTH-01(POST /api/v1/auth/login) 요청, SignUp.jsx에 MEM-01(POST /api/v1/members) 요청을 API 명세 제안값으로 fetch를 써서 추가했다(IMPLEMENTING, 미커밋). lint·build를 통과했고, 로그인 요청의 Method·URL·Content-Type·Body가 브라우저에서 전송되는 것을 확인했다. 다만 백엔드 미구축으로 응답은 Vite 개발 서버의 404였고 실제 서버 통신 성공은 현재 검증 불가다. 회원가입 요청은 버튼이 중복 확인·이메일 인증 API 부재로 활성화되지 않아 화면에서 보내지 못했다. 사용자 지시(17:13Z)에 따라 백엔드 주소·Vite proxy·환경변수 방식, AUTH-01 인증 전달 방식, 중복 확인·이메일 인증 API는 백엔드 구축 후 결정하도록 보류하고 작업을 BLOCKED로 두었다(E004). 브라우저 관찰 근거로 LOGIN-AC-02·03·07을 MET으로 반영했다(LOGIN 8/13).

## 원본 작업 기록

- 2026-10-01T17:21:59Z · [로그인·회원가입 화면 API 요청 연결 (MEM-01·AUTH-01, 백엔드 NOT_IMPLEMENTED)](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/9b912c79da62dbc777717d23493900b0afbad247/ai_team_docs/docs/worklogs/member-auth-api-001__jb__20261001T165919Z.md)

## 기록 문서 변경 커밋

- 2026-10-02 02:17 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add login and signup API requests](../commits/FE-cbfaa92d2580c241199e8f7c0026439bb6a6299d.md)
- 2026-10-02 02:25 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [docs: sync login and signup integration status to PR_REVIEW](../commits/FE-5af6b8972b77d3db2ab863b2e14ed5975d1d3ded.md)
- 2026-10-10 22:36 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #4 from 26-2-CapstoneDesign/jb](../commits/FE-cdb933992fe4da972872931cab937b6294ed1241.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
