# 관리자 1:1 문의 조회·답변 (WBS 13.07)

- 기능 ID: `WBS-13-07-ADMIN-INQUIRY`

## 저장소별 기능 분석

### BackEnd

관리자 문의 목록·상세·답변 등록 API 3개와 운영 개요 openInquiryCount 를 구현했다. V14 member_inquiry 를 그대로 쓰며 마이그레이션은 없다. WebMvc·단위·격리 MySQL(V4~V14 실제 적용) 테스트가 통과했고 PR 검토가 남았다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/3d300cc8d9eed28dbced3143e133eede623971d3/youth-guide-api/docs/features/WBS-13-07-ADMIN-INQUIRY.md)

문서화된 코드 연결:

- AdminInquiryCommandService → AdminAuditRepository

## 관련 작업

- [WBS-13-07-ADMIN-INQUIRY](../work/AUTO-BE-WBS-13-07-ADMIN-INQUIRY.md)

## 기록 문서 변경 커밋

- 2026-11-14 20:27 KST · [upbit123](../people/e18eadd07160.md) · [13.07 : 관리자 문의 기능 기록·작업 로그·현황 갱신, PRD-ADMIN 범위 밖 문장 정정](../commits/BE-d63722ae9aa2c0612dc466f3041fac54231804ae.md)
- 2026-11-24 01:36 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #58 from 26-2-CapstoneDesign/jh-13-07-admin-inquiry](../commits/BE-b66833f2fc58e3125c743b2e187d9e39c069ed84.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
