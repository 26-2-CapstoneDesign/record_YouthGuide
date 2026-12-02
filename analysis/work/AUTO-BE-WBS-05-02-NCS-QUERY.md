# WBS 05.02 NCS 버전·분류 조회 API 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-05-02-NCS-QUERY`
- 원본 기록 시각: 2026-11-01T10:45:00Z
- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `STATIC_ONLY`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

명세 NCS-01(버전 목록)·NCS-02(버전별 분류 목록) 조회 API를 구현했다. 공개 GET이며 ID는 문자열, 계층은 parentCategoryId로 표현한다. DB 변경은 없고, NCS 데이터 적재(05.01)는 별도 작업이라 데이터가 없으면 빈 목록을 돌려준다. 자격증 분류 필터는 범위에서 제외했다. Gradle 테스트는 사용자 환경에서 실행 필요.

## 원본 작업 기록

- 2026-11-01T10:45:00Z · [WBS 05.02 NCS 버전·분류 조회 API 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3d300cc8d9eed28dbced3143e133eede623971d3/youth-guide-api/docs/worklogs/WBS-05-02-NCS-QUERY__claude__20261101T104500Z.md)

## 기록 문서 변경 커밋

- 2026-11-01 20:18 KST · [eoyan](../people/246b1d12d2ef.md) · [05.02 : NCS 버전·분류 조회 API](../commits/BE-a08e80621e860253691d89e8890840759eeee540.md)
- 2026-11-07 21:32 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #24 from 26-2-CapstoneDesign/feature-05-02-ncs-query](../commits/BE-b906cf81de007be1ee09f8388de067ff17f1436c.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)
- 2026-11-09 21:57 KST · [김혜린](../people/596e11d9245e.md) · [Merge remote-tracking branch 'origin/develop' into feature-08-04-home-upcoming-schedule](../commits/BE-d3a120ee18d63b4916844c4a0a842019f9f821b3.md)
- 2026-11-09 22:02 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-07-home-certificate-recommend](../commits/BE-0a631781b631fde9709ba46633eb1fc300f2e64e.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
