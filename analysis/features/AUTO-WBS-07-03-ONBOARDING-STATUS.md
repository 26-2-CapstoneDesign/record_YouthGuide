# 온보딩 완료·건너뛰기 상태 조회·저장 API (WBS 07.03, ONB-01/02)

- 기능 ID: `WBS-07-03-ONBOARDING-STATUS`

## 저장소별 기능 분석

### BackEnd

회원별 온보딩 상태(NOT_STARTED/COMPLETED/SKIPPED)를 조회·저장하는 ONB-01/02 API와 member_onboarding 테이블(V17)을 구현했다. 단위 테스트를 작성했으나 Gradle 실행은 사용자 환경에서 필요하다. 커밋·PR·사람 검토가 남아 있다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `NOT_RUN`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3d300cc8d9eed28dbced3143e133eede623971d3/youth-guide-api/docs/features/WBS-07-03-ONBOARDING-STATUS.md)

## 관련 작업

- [WBS-07-03-ONBOARDING-STATUS](../work/AUTO-BE-WBS-07-03-ONBOARDING-STATUS.md)

## 기록 문서 변경 커밋

- 2026-11-16 13:21 KST · [eoyan](../people/246b1d12d2ef.md) · [07.03 : 온보딩 상태 기능 기록과 작업 기록 추가](../commits/BE-1ebf0ee32155b0b65d59b11f9ccbe99e846e093b.md)
- 2026-11-18 11:37 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #64 from 26-2-CapstoneDesign/feature-07-03-onboarding-status](../commits/BE-58abd273e3876228fcf107c11f4711cbfc86a9d8.md)
- 2026-11-24 01:29 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into jh-13-07-admin-inquiry](../commits/BE-e609e92320db3ef9ee8d7b058a869d12da376d23.md)
- 2026-11-24 01:30 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/import-certificate-classification](../commits/BE-8303c8847a9c47c7f84933a7969ca8603a70a52c.md)
- 2026-11-24 01:31 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix-community-full-block](../commits/BE-d9c0723b8cffa7e5fddaf6955bff87144a9839f9.md)
- 2026-11-24 01:32 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/admin-mysql-test-baseline](../commits/BE-2c863b4ee3e24a6c1cc9ffc2d5856d390a74b23b.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
