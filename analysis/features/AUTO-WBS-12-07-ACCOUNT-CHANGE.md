# 아이디·비밀번호·닉네임 변경 API (WBS 12.07 일부)

- 기능 ID: `WBS-12-07-ACCOUNT-CHANGE`

## 저장소별 기능 분석

### BackEnd

로그인한 본인의 아이디 변경(PUT /api/v1/me/login-name)과 비밀번호 변경(PUT /api/v1/me/password)을 구현했다. 둘 다 현재 비밀번호를 확인하고 지금 기기 로그인은 유지한다. 2026-11-20 닉네임 변경(PUT /api/v1/me/nickname, 본인 확인 없음)을 추가했다. DB 변경은 없다. 회원 탈퇴는 약관(06.05) 이후로 범위에서 뺐다. Gradle 실행은 사용자 환경에서 필요하다.

- 원본 문서의 implementation_status: `IMPLEMENTING`
- 원본 문서의 verification_status: `NOT_RUN`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ba3adce88c5049c8b541b6dfc6e438fb2212b5d/youth-guide-api/docs/features/WBS-12-07-ACCOUNT-CHANGE.md)

## 관련 작업

- [WBS-12-07-ACCOUNT-CHANGE](../work/AUTO-BE-WBS-12-07-ACCOUNT-CHANGE.md)

## 기록 문서 변경 커밋

- 2026-11-18 10:55 KST · [eoyan](../people/246b1d12d2ef.md) · [12.07 : 아이디·비밀번호 변경 기능 기록과 작업 기록 추가](../commits/BE-fdf021691c1aa076abb9979067d1c0d2f47831fd.md)
- 2026-11-18 11:32 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #65 from 26-2-CapstoneDesign/feature-12-07-account-change](../commits/BE-f02f6a28d8f9bb9f4f44839458342ad228e8a2d5.md)
- 2026-11-20 22:00 KST · [eoyan](../people/246b1d12d2ef.md) · [12.07 : 닉네임 변경 API 추가](../commits/BE-41fdb3354fc67f51c785b1ff4f3c012a6d8d2abf.md)
- 2026-11-20 22:06 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #68 from 26-2-CapstoneDesign/feature-12-07-nickname-change](../commits/BE-3f2c8a49b72aa70d5168a33889f7cc1a093813a0.md)
- 2026-11-24 01:29 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into jh-13-07-admin-inquiry](../commits/BE-e609e92320db3ef9ee8d7b058a869d12da376d23.md)
- 2026-11-24 01:30 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/import-certificate-classification](../commits/BE-8303c8847a9c47c7f84933a7969ca8603a70a52c.md)
- 2026-11-24 01:31 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix-community-full-block](../commits/BE-d9c0723b8cffa7e5fddaf6955bff87144a9839f9.md)
- 2026-11-24 01:32 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/admin-mysql-test-baseline](../commits/BE-2c863b4ee3e24a6c1cc9ffc2d5856d390a74b23b.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
