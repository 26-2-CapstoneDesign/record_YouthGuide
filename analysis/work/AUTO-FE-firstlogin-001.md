# 최초 로그인 관심 자격증 선택 페이지 UI (mock 데이터, 백엔드 NOT_IMPLEMENTED)

- 저장소: FrontEnd
- 작업 ID: `firstlogin-001`
- 원본 기록 시각: 2026-10-02T11:29:24Z
- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

첨부 시안을 기준으로 관심 자격증 선택 온보딩 페이지(FirstLogin.jsx·FirstLogin.css, E008에서 InterestOnboarding에서 이름 변경)를 만들었다(IMPLEMENTING, 미커밋). App.jsx에는 백엔드 구축 전 UI 확인용 임시 직접 접근 경로 /onboarding/certifications를 개발 서버(import.meta.env.DEV)에서만 등록했다(E005). 관심 목록·관심 취소·상세보기 이동·페이지네이션·검색·분류 필터·추천 추가·취득한 자격증 등록/삭제(E009)·완료 안내는 화면 안의 mock 데이터로만 동작하며, API 호출은 하지 않는다. lint·build 통과와 브라우저 동작 확인을 마쳤다. 기능 등록(feature_id·완료 기준)과 완료 후 이동 방식은 사람 결정을 기다린다.

## 원본 작업 기록

- 2026-10-02T11:29:24Z · [최초 로그인 관심 자격증 선택 페이지 UI (mock 데이터, 백엔드 NOT_IMPLEMENTED)](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/9b912c79da62dbc777717d23493900b0afbad247/ai_team_docs/docs/worklogs/firstlogin-001__jb__20261002T110244Z.md)

## 기록 문서 변경 커밋

- 2026-10-02 20:39 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [feat: add first login certificate onboarding page](../commits/FE-e869cdcc6ff246ce1ddd0051e215fdbe05d59c1e.md)
- 2026-10-02 20:42 KST · [KimJungbin](../people/3ad0ae45eff4.md) · [docs: rename first login task id to firstlogin-001](../commits/FE-5dcb48303aa817a546ff7a7f82ad617bb35b77ae.md)
- 2026-10-10 22:36 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #4 from 26-2-CapstoneDesign/jb](../commits/FE-cdb933992fe4da972872931cab937b6294ed1241.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
