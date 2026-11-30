# WBS 07.01 관심 자격증 목록·등록·해제 API 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-07-01-CERTIFICATE-INTEREST`
- 원본 기록 시각: 2026-10-31T20:50:00Z
- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 work_status: `WAITING_APPROVAL`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`

## 작업 분석

명세 INT-01~03(관심 자격증 목록·등록·해제)을 구현했다. 등록·해제는 여러 번 보내도 204이고, 중복 등록 시 처음 등록 시각을 유지한다. 추천 자격증 등 다른 기능이 재사용할 수 있게 관심 자격증 ID 조회 서비스 메서드를 두었다. DB 변경은 없다. 이 환경에서는 의존성을 받을 수 없어 Gradle 테스트는 실행하지 못했고 javac 구문 확인만 했다.

## 원본 작업 기록

- 2026-10-31T20:50:00Z · [WBS 07.01 관심 자격증 목록·등록·해제 API 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ba3adce88c5049c8b541b6dfc6e438fb2212b5d/youth-guide-api/docs/worklogs/WBS-07-01-CERTIFICATE-INTEREST__claude__20261031T205000Z.md)

## 기록 문서 변경 커밋

- 2026-11-01 06:18 KST · [eoyan](../people/246b1d12d2ef.md) · [07.01 : 관심 자격증 목록·등록·해제 API](../commits/BE-9f0079e1a1898b419453cea9451c85b71e623d9c.md)
- 2026-11-01 20:35 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #22 from 26-2-CapstoneDesign/feature-07-01-certificate-interest](../commits/BE-d81765b856402d68772f6b2ee0e3d459304de4ec.md)
- 2026-11-02 01:23 KST · [kkland100](../people/4983bcd26db5.md) · [09.01-modify-002 : 시험후기 상세 조회 liked 및 숨김 정책 충돌 해결](../commits/BE-ee7a3eb769505f3bda9d1b034488e0fd5f0ae02c.md)
- 2026-11-02 04:52 KST · [kkland100](../people/4983bcd26db5.md) · [Merge remote-tracking branch 'origin/develop' into feature-review-profanity-filter](../commits/BE-522f780c1db16046f7c70e2402d9b8667473147d.md)
- 2026-11-05 09:23 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-04-home-upcoming-schedule](../commits/BE-c67162fe44d1f97f2b244ddd74282b6440d798e6.md)
- 2026-11-07 04:44 KST · [upbit123](../people/e18eadd07160.md) · [merge: develop을 jh에 반영 (금칙어 필터·이용 제한 가드 병합)](../commits/BE-125a46d940510e9a5467e118102eb51202796eed.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
