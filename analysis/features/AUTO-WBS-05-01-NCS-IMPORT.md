# 기능 상세 기록: WBS-05-01 NCS 표준체계·직무–자격증 매핑 관리자 불러오기

- 기능 ID: `WBS-05-01-NCS-IMPORT`

## 저장소별 기능 분석

### BackEnd

관리자 공공데이터 불러오기(13.17·13.18 미리보기 → 반영)에 NCS_STANDARD(NCS 기준정보 대~세분류·능력단위)와 NCS_CERTIFICATE_MAPPING(워크넷 LOD 자격증유사도 → ncs_certificate_mapping)을 추가했다. V16, 클라이언트 2개, 판정기 2개, 반영 경로를 구현했고 단위·격리 MySQL 테스트가 통과했다. 사람 검토, 공용·운영 DB V16 적용, 서버 .env 키 설정, 실제 적재가 남았다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PASSED`
- 원본 문서의 integration_status: `PR_REVIEW`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/features/WBS-05-01-NCS-IMPORT.md)

문서화된 코드 연결:

- src/main/java/com/youthguide/api/admin/service/NcsApiClient.java → null
- src/main/java/com/youthguide/api/admin/service/WorknetLodClient.java → null

## 관련 작업

- [WBS-05-01-NCS-IMPORT](../work/AUTO-BE-WBS-05-01-NCS-IMPORT.md)

## 기록 문서 변경 커밋

- 2026-11-15 12:34 KST · [upbit123](../people/e18eadd07160.md) · [05.01 : 기능 기록·작업 기록·현황·모듈 표·용어(PROPOSED) 갱신](../commits/BE-570bf7e2bc9675dcc0da534edc18e34c0e85a28c.md)
- 2026-11-15 12:35 KST · [upbit123](../people/e18eadd07160.md) · [05.01 : 기록에 PR #61 연결(PR_REVIEW)](../commits/BE-060c64bcc36ef66c9ee8a017fca485ae21266a53.md)
- 2026-11-16 14:01 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #61 from 26-2-CapstoneDesign/jh-05-01-ncs-import](../commits/BE-6159163193e08e2689b5c61bce715026d4b420e6.md)
- 2026-11-19 14:23 KST · [upbit123](../people/e18eadd07160.md) · [05.01 : 기능 기록에 03 NODATA_ERROR 처리 결정(D19) 추가](../commits/BE-1807709706c94906ec756ddfed8ad1d41814a790.md)
- 2026-11-19 14:28 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #67 from 26-2-CapstoneDesign/jh-05-01-ncs-nodata](../commits/BE-ef32c0b53d7273268adb135dc18e8e0278eb9829.md)
- 2026-11-21 22:42 KST · [upbit123](../people/e18eadd07160.md) · [05.01 : 워크넷 LOD 404·5xx 를 쉬고 다시 부르도록 재시도 추가](../commits/BE-1c18aeda19a18c7d826191c697c4798535e08ede.md)
- 2026-11-21 22:50 KST · [upbit123](../people/e18eadd07160.md) · [Merge pull request #71 from 26-2-CapstoneDesign/jh-05-01-lod-retry](../commits/BE-86b07a527604d4e36ef36c28177f83dfe5357823.md)
- 2026-11-24 01:29 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into jh-13-07-admin-inquiry](../commits/BE-e609e92320db3ef9ee8d7b058a869d12da376d23.md)
- 2026-11-24 01:30 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/import-certificate-classification](../commits/BE-8303c8847a9c47c7f84933a7969ca8603a70a52c.md)
- 2026-11-24 01:31 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix-community-full-block](../commits/BE-d9c0723b8cffa7e5fddaf6955bff87144a9839f9.md)
- 2026-11-24 01:32 KST · [upbit123](../people/e18eadd07160.md) · [Merge remote-tracking branch 'origin/develop' into fix/admin-mysql-test-baseline](../commits/BE-2c863b4ee3e24a6c1cc9ffc2d5856d390a74b23b.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
