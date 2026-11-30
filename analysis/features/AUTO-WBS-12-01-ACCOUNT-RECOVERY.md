# 아이디 찾기·비밀번호 재설정 API (WBS 12.01)

- 기능 ID: `WBS-12-01-ACCOUNT-RECOVERY`

## 저장소별 기능 분석

### BackEnd

로그인하지 않은 사용자가 이름 + 가입 이메일 인증으로 아이디를 찾고 비밀번호를 재설정하는 API를 구현했다. 계정 유무와 관계없이 같은 응답을 준다. DB 변경은 없다. Gradle 실행은 사용자 환경에서 필요하다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `NOT_RUN`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ba3adce88c5049c8b541b6dfc6e438fb2212b5d/youth-guide-api/docs/features/WBS-12-01-ACCOUNT-RECOVERY.md)

## 관련 작업

- [WBS-12-01-ACCOUNT-RECOVERY](../work/AUTO-BE-WBS-12-01-ACCOUNT-RECOVERY.md)

## 기록 문서 변경 커밋

- 2026-11-18 14:23 KST · [eoyan](../people/246b1d12d2ef.md) · [12.01 : 아이디 찾기·비밀번호 재설정 API 추가](../commits/BE-e91bcf7db09798bf1974e55cf3e41d0a743047b6.md)
- 2026-11-18 15:24 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #66 from 26-2-CapstoneDesign/feature-12-01-account-recovery](../commits/BE-ae1df9c47a2274ab9152746bef9a50d79c3dd001.md)
- 2026-11-24 01:29 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into jh-13-07-admin-inquiry](../commits/BE-e609e92320db3ef9ee8d7b058a869d12da376d23.md)
- 2026-11-24 01:30 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/import-certificate-classification](../commits/BE-8303c8847a9c47c7f84933a7969ca8603a70a52c.md)
- 2026-11-24 01:31 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix-community-full-block](../commits/BE-d9c0723b8cffa7e5fddaf6955bff87144a9839f9.md)
- 2026-11-24 01:32 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/admin-mysql-test-baseline](../commits/BE-2c863b4ee3e24a6c1cc9ffc2d5856d390a74b23b.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
