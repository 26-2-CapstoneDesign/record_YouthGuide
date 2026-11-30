# feat: 홈 캘린더 월별 최신 일정 조회 API

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [ta4oozlp719](../people/596e11d9245e.md)
- 작성 시각: 2026-10-17 21:27 KST (`2026-10-17T21:27:38+09:00`)
- 커밋 시각: 2026-10-17 21:27 KST (`2026-10-17T21:27:38+09:00`)
- 커미터: ta4oozlp719
- 원본: [커밋 `f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa)

## 변경 파일

- `M` [youth-guide-api/src/main/java/com/youthguide/api/certificate/service/CertificateQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/certificate/service/CertificateQueryService.java)
- `D` [youth-guide-api/src/main/java/com/youthguide/api/home/controller/.gitkeep](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/controller/.gitkeep)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberCertificateInterest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberCertificateInterest.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberCertificateInterestId.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberCertificateInterestId.java)
- `D` [youth-guide-api/src/main/java/com/youthguide/api/home/dto/.gitkeep](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/dto/.gitkeep)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/dto/CalendarResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/dto/CalendarResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/projection/CalendarEventProjection.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/repository/projection/CalendarEventProjection.java)
- `D` [youth-guide-api/src/main/java/com/youthguide/api/home/service/.gitkeep](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/service/.gitkeep)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarServiceTest.java)

**왜**: 홈 화면에서 사용자가 관심 등록한 자격증의 월별 시험 일정을 보여주기 위한 조회 API가 필요해 보이나, 명시된 동기 근거는 제목 외에 없음. 동기 근거 부족

**무엇을**: CalendarController·CalendarService·CalendarQueryRepository·DTO/projection·MemberCertificateInterest 엔티티가 추가되어 회원별 월 단위 일정을 조회하고, CertificateQueryService.EVENT_LABEL을 public으로 바꿔 라벨을 재사용함. 단위 테스트 포함

**어떻게**: 연도·월 미지정 시 Asia/Seoul 기준 현재 월을 사용하며, 네이티브 쿼리로 관심 자격증의 최신 revision 일정을 월 범위와 겹치는지 필터링. diff가 일부만 제공되어 .gitkeep 삭제와 DB 스키마·엔티티 매핑 실제 존재 여부는 확인 불가

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java), [youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java), [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java), [youth-guide-api/src/main/java/com/youthguide/api/certificate/service/CertificateQueryService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/main/java/com/youthguide/api/certificate/service/CertificateQueryService.java), [youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f6c51b1eab69ff1eaac4f3bc3774ddccb5123aaa/youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarServiceTest.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
