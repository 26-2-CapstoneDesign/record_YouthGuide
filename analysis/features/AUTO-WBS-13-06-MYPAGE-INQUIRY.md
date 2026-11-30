# 마이페이지 1:1 문의 작성·목록·상세 조회 (WBS 13.06, 계약 WBS 13.05)

- 기능 ID: `WBS-13-06-MYPAGE-INQUIRY`

## 저장소별 기능 분석

### BackEnd

로그인 회원이 마이페이지에서 1:1 문의를 작성하고 본인 문의 목록·상세·관리자 답변을 조회하는 INQ-01~03 API 와 V14 member_inquiry 마이그레이션을 구현했다. 로컬 youth_guide 에 V11·V14 를 적용했고 youth_guide 기준 MySQL 통합 14건과 전체 스위트를 통과했다. 공용 DB 적용·박준현 확인(J1~J11)·13.07 관리자 API·커밋·PR·사람 검토가 남아 있다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ba3adce88c5049c8b541b6dfc6e438fb2212b5d/youth-guide-api/docs/features/WBS-13-06-MYPAGE-INQUIRY.md)

문서화된 코드 연결:

- MyInquiryController → MemberInquiryRepository

## 관련 작업

- [WBS-13-06-MYPAGE-INQUIRY](../work/AUTO-BE-WBS-13-06-MYPAGE-INQUIRY.md)

## 기록 문서 변경 커밋

- 2026-11-12 02:37 KST · [kkland100](../people/4983bcd26db5.md) · [docs: 13.05·13.06 문의 기능 설계 및 검증 기록](../commits/BE-76e57a3339d10bd5715a80348863d90d139a9f07.md)
- 2026-11-14 02:48 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #57 from 26-2-CapstoneDesign/feature-13-06-mypage-inquiry](../commits/BE-358ec0abc3319db527afffdb51feeed81077167a.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
