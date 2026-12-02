# WBS 12.03 취득 자격증 취득일 반영 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-12-03-ACQUIRED-CERTIFICATE`
- 원본 기록 시각: 2026-11-08T12:35:00Z
- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `STATIC_ONLY`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

PR #52(V13, member_certificate_holding.acquired_on DATE NULL)가 develop에 들어와 ACQ-01·02에 취득일을 반영했다. 등록 요청에 acquiredDate(YYYY-MM-DD, 생략 가능)를 받고 목록 응답에 acquiredDate를 내려준다. 같은 자격증을 다시 등록하면 취득일만 마지막 값으로 바뀌고 처음 등록 시각은 유지된다. 오늘(한국 시간) 이후 날짜는 400 INVALID_INPUT. 이 브랜치에 마이그레이션은 추가하지 않았다. Gradle 테스트는 사용자 환경에서 실행 필요.

## 원본 작업 기록

- 2026-11-01T11:05:00Z · [WBS 12.03 취득 자격증 조회·등록·삭제 API 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3d300cc8d9eed28dbced3143e133eede623971d3/youth-guide-api/docs/worklogs/WBS-12-03-ACQUIRED-CERTIFICATE__claude__20261101T110500Z.md)
- 2026-11-08T12:35:00Z · [WBS 12.03 취득 자격증 취득일 반영 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3d300cc8d9eed28dbced3143e133eede623971d3/youth-guide-api/docs/worklogs/WBS-12-03-ACQUIRED-CERTIFICATE__claude__20261108T123500Z.md)

## 기록 문서 변경 커밋

- 2026-11-01 20:20 KST · [eoyan](../people/246b1d12d2ef.md) · [12.03 : 취득 자격증 목록·등록·삭제 API (ACQ-01~03, 취득일 제외)](../commits/BE-6fab78cbde109e8ffbbc5bcde3aca96b69a71b92.md)
- 2026-11-08 21:26 KST · [eoyan](../people/246b1d12d2ef.md) · [12.03 : 취득 자격증 취득일(acquiredDate) 저장·조회](../commits/BE-43cdc402525e8cf1a20e38f0798f631141d20511.md)
- 2026-11-08 21:31 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #25 from 26-2-CapstoneDesign/feature-12-03-acquired-certificate](../commits/BE-3755dfef871790068859cf0327497062cf6c9473.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
