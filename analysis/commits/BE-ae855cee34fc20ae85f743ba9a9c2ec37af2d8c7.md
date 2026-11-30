# feat: 홈 자격증 추천 API 추가

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [ta4oozlp719](../people/596e11d9245e.md)
- 작성 시각: 2026-11-07 19:05 KST (`2026-11-07T19:05:40+09:00`)
- 커밋 시각: 2026-11-07 19:05 KST (`2026-11-07T19:05:40+09:00`)
- 커미터: ta4oozlp719
- 원본: [커밋 `ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7)

## 변경 파일

- `A` [youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/CertificateGrade.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/CertificateGrade.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CertificateRecommendController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CertificateRecommendController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/dto/CertificateRecommendResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/home/dto/CertificateRecommendResponse.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java)
- `A` [youth-guide-api/src/main/resources/db/migration/V11__add_certificate_classification.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/resources/db/migration/V11__add_certificate_classification.sql)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/certificate/domain/CertificateGradeTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/test/java/com/youthguide/api/certificate/domain/CertificateGradeTest.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java)

**왜**: PR 제목은 홈 자격증 추천 API 추가를 명시하나, 본문·컨텍스트가 없어 구체적 동기 근거 부족. 추천 기능 도입 목적으로만 추정 가능.

**무엇을**: 자격증 등급(CertificateGrade), 추천 컨트롤러·서비스·DTO·쿼리 리포지토리, 추천 사유 도메인, DB 마이그레이션 V11, 관련 테스트 클래스 골격이 신규 추가됨. 모든 클래스가 빈 클래스 형태로 실제 로직 기여는 확인되지 않음.

**어떻게**: 각 파일이 선언만 있고 메서드·필드가 없어 실제 동작·다른 코드와의 연결·변경 효과는 확인 불가. 마이그레이션 V11 SQL도 빈 파일. diff가 전체 제공되었으나 구현 부재로 판단 한계.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CertificateRecommendController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CertificateRecommendController.java), [youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java), [youth-guide-api/src/main/resources/db/migration/V11__add_certificate_classification.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ae855cee34fc20ae85f743ba9a9c2ec37af2d8c7/youth-guide-api/src/main/resources/db/migration/V11__add_certificate_classification.sql)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
