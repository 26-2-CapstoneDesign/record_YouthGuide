# WBS 12.06 시험후기 신고

- 기능 ID: `WBS-12-06-REVIEW-REPORT`

## 저장소별 기능 분석

### BackEnd

로그인 사용자의 시험후기 신고 접수, 사유 검증, 본인·중복 신고 차단과 신고자 개인 숨김을 구현했다. 신고 건수만으로 hidden_at을 자동 설정하지 않으며, 전체·개인 숨김은 게시글과 댓글 조회·쓰기 API에서 동일하게 404로 처리한다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `LOCAL_ONLY`
- 원본 문서의 deployment_status: `NOT_APPLICABLE`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e36dda96b198ed8dc1c08bc09ebd05d2708a150c/youth-guide-api/docs/features/WBS-12-06-REVIEW-REPORT.md)

## 관련 작업

- [WBS-12-06-REVIEW-REPORT](../work/AUTO-BE-WBS-12-06-REVIEW-REPORT.md)

## 기록 문서 변경 커밋

- 2026-10-17 20:56 KST · [kkland100](../people/4983bcd26db5.md) · [12.06 : 시험후기 신고 및 자동 숨김 API](../commits/BE-a063373e5ec8c00d11d8e79d0c5d351ec04c04eb.md)
- 2026-10-21 02:03 KST · [kkland100](../people/4983bcd26db5.md) · [12.06-modify-001 : 신고 누적 자동 숨김 로직 제거](../commits/BE-637baf2661f354e3fee2880b33572b2d10bb7ed5.md)
- 2026-10-30 01:13 KST · [upbit123](../people/e18eadd07160.md) · [13.03 : 신고 접수 및 공개 조회 선행 기능 통합](../commits/BE-fa29192c62261396a41ad615d78963107efd1881.md)
- 2026-11-02 00:14 KST · [kkland100](../people/4983bcd26db5.md) · [12.06-modify-002 : 숨김 게시글 댓글 API 접근 차단](../commits/BE-9515f63a732d0c189b88c475d4069f2f966e7212.md)
- 2026-11-02 00:18 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #11 from 26-2-CapstoneDesign/feature-12-06-review-report](../commits/BE-ec12b9a6f004470270dd6a1892dae2e67acf60bd.md)
- 2026-11-02 01:23 KST · [kkland100](../people/4983bcd26db5.md) · [09.01-modify-002 : 시험후기 상세 조회 liked 및 숨김 정책 충돌 해결](../commits/BE-ee7a3eb769505f3bda9d1b034488e0fd5f0ae02c.md)
- 2026-11-02 04:52 KST · [kkland100](../people/4983bcd26db5.md) · [Merge remote-tracking branch 'origin/develop' into feature-review-profanity-filter](../commits/BE-522f780c1db16046f7c70e2402d9b8667473147d.md)
- 2026-11-05 09:23 KST · [김혜린](../people/596e11d9245e.md) · [Merge branch 'develop' into feature-08-04-home-upcoming-schedule](../commits/BE-c67162fe44d1f97f2b244ddd74282b6440d798e6.md)
- 2026-11-06 02:37 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #20 from 26-2-CapstoneDesign/jh-13-03-report-actions](../commits/BE-0007192af027006eb00809444ffaffaa503c9e95.md)
- 2026-11-07 04:44 KST · [upbit123](../people/e18eadd07160.md) · [merge: develop을 jh에 반영 (금칙어 필터·이용 제한 가드 병합)](../commits/BE-125a46d940510e9a5467e118102eb51202796eed.md)
- 2026-11-07 21:30 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-05-02-ncs-query](../commits/BE-ff83f10bc12d80767bbcfadb4246599bd355b80e.md)
- 2026-11-08 20:23 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-02-job-preference](../commits/BE-e59070e3b2e10b2940207bc81ad05a40604976e3.md)
- 2026-11-08 21:25 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate](../commits/BE-af59df7e560f413ec7d22028f2e50c01632f9b64.md)
- 2026-11-09 06:29 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge branch 'develop' into feature-08-02-home-calendar-session-hide](../commits/BE-31298ad644524277f0d15603341de49ae938b891.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
