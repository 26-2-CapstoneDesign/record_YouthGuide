# 12.03 : 취득 자격증 목록·등록·삭제 API (ACQ-01~03, 취득일 제외)

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-01 20:20 KST (`2026-11-01T11:20:10Z`)
- 커밋 시각: 2026-11-01 20:20 KST (`2026-11-01T11:20:10Z`)
- 커미터: eoyan
- 원본: [커밋 `6fab78cbde109e8ffbbc5bcde3aca96b69a71b92`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92)

## 변경 파일

- `A` [youth-guide-api/docs/worklogs/WBS-12-03-ACQUIRED-CERTIFICATE__claude__20261101T110500Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/docs/worklogs/WBS-12-03-ACQUIRED-CERTIFICATE__claude__20261101T110500Z.md)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/personalization/controller/MyAcquiredCertificateController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/controller/MyAcquiredCertificateController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/personalization/domain/MemberCertificateHolding.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/domain/MemberCertificateHolding.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateCreateRequest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateCreateRequest.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/personalization/repository/MemberCertificateHoldingRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/repository/MemberCertificateHoldingRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/personalization/service/CertificateHoldingService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/service/CertificateHoldingService.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/personalization/controller/MyAcquiredCertificateControllerTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/test/java/com/youthguide/api/personalization/controller/MyAcquiredCertificateControllerTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/personalization/service/CertificateHoldingServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/test/java/com/youthguide/api/personalization/service/CertificateHoldingServiceTest.java)

**왜**: 취득 자격증을 사용자가 직접 등록·조회·삭제할 수 있도록 WBS 12.03 계약(ACQ-01~03)을 구현하려는 목적이다. 취득일 컬럼이 없어 이번 범위에서 취득일은 제외했다고 worklog에 명시됨.

**무엇을**: 자격증 목록 조회(GET), 등록(POST, 중복은 204로 무시), 삭제(DELETE) 컨트롤러·서비스·리포지토리·DTO와 관련 테스트를 추가했다. 기존 member_certificate_holding 테이블을 사용하며 DB 스키마 변경은 없다.

**어떻게**: 등록 시 자격증 존재를 확인하고 ON DUPLICATE KEY로 중복을 무시하며, 삭제는 없어도 204를 반환한다. 전체 diff가 아닌 일부만 제공되어 테스트 본문과 나머지 의존 클래스(SelectedCertificateRow 등)는 확인 불가. 테스트 실행 결과는 근거 없음.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/personalization/controller/MyAcquiredCertificateController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/controller/MyAcquiredCertificateController.java), [youth-guide-api/src/main/java/com/youthguide/api/personalization/service/CertificateHoldingService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/service/CertificateHoldingService.java), [youth-guide-api/src/main/java/com/youthguide/api/personalization/repository/MemberCertificateHoldingRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/repository/MemberCertificateHoldingRepository.java), [youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateResponse.java), [youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateCreateRequest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/6fab78cbde109e8ffbbc5bcde3aca96b69a71b92/youth-guide-api/src/main/java/com/youthguide/api/personalization/dto/AcquiredCertificateCreateRequest.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
