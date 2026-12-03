# WBS 12.02 최초 로그인 관심·현재 직무 조회·저장 API 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-12-02-JOB-PREFERENCE`
- 원본 기록 시각: 2026-11-01T10:55:00Z
- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `STATIC_ONLY`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

WBS 계약안 JOB-01~04(관심 직무·현재 직무 조회·저장)를 구현했다. 기존 member_ncs_preference 테이블을 selection_purpose(INTEREST_JOB/CURRENT_JOB)로 나눠 쓰며 DB 변경은 없다. 저장은 목적별 전체 교체이고, 최초 로그인과 마이페이지가 같은 API를 쓴다(10/24 회의 후 분담: 김나연 단독). 추천(REC-01)용 관심 직무 ID 조회 메서드를 두었다. Gradle 테스트는 사용자 환경에서 실행 필요.

## 원본 작업 기록

- 2026-11-01T10:55:00Z · [WBS 12.02 최초 로그인 관심·현재 직무 조회·저장 API 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/worklogs/WBS-12-02-JOB-PREFERENCE__claude__20261101T105500Z.md)

## 기록 문서 변경 커밋

- 2026-11-01 20:19 KST · [eoyan](../people/246b1d12d2ef.md) · [12.02 : 관심 직무·현재 직무 조회·저장 API (JOB-01~04)](../commits/BE-378dbf7b263599fd78586242b78a3ae6ba07f455.md)
- 2026-11-09 02:37 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #53 from 26-2-CapstoneDesign/feature-12-02-job-preference](../commits/BE-426d57fc5c76a8141628065833119b6a7952f6f7.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
