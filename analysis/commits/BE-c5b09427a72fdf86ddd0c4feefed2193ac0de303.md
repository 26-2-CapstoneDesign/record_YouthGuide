# feat: 홈 자격증 추천에 관심 직무 단계 추가 및 진행중 일정 포함

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [김혜린](../people/596e11d9245e.md)
- 작성 시각: 2026-11-14 22:15 KST (`2026-11-14T22:15:12+09:00`)
- 커밋 시각: 2026-11-14 22:15 KST (`2026-11-14T22:15:12+09:00`)
- 커미터: GitHub
- 원본: [커밋 `c5b09427a72fdf86ddd0c4feefed2193ac0de303`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/c5b09427a72fdf86ddd0c4feefed2193ac0de303)

## 변경 파일

- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/personalization/repository/MemberCertificateHoldingRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/java/com/youthguide/api/personalization/repository/MemberCertificateHoldingRepository.java)
- `A` [youth-guide-api/src/main/resources/db/migration/V15__create_ncs_certificate_mapping.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/resources/db/migration/V15__create_ncs_certificate_mapping.sql)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java)

**왜**: PR 본문과 커밋 메시지에 명시된 동기 근거는 없음. 코드상으로는 관심 직무 기반 추천 단계를 추가하고, 일정 추천에서 이미 진행 중인 일정도 포함하도록 하는 목적으로 보임.

**무엇을**: RecommendReason에 INTEREST_JOB 추가, 관심 직무(NCS 카테고리 계층) 기반 자격증 조회 쿼리와 등급순 정렬 추가, 취득 자격증 제외, 일정 쿼리를 ends_on 기준 진행중 포함으로 변경, NCS-자격증 매핑 테이블 마이그레이션 V15 추가, 관련 테스트 3개 추가.

**어떻게**: 관심 직무 쿼리는 재귀 CTE로 선택 카테고리의 하위 분류까지 펼쳐 APPROVED 매핑 자격증을 찾고, 서비스에서 관심 자격증·취득 자격증을 제외한 뒤 등급순으로 채운다. 일정 쿼리는 종료일 기준 필터와 시작일 보정 정렬로 진행중 일정을 포함한다. 매핑 테이블은 APPROVED일 때 검토 정보를 요구하는 체크 제약을 가진다. 다만 diff가 전체이긴 하나 NCS 카테고리·선호 테이블 스키마와 MemberCertificateHolding 엔티티는 제공되지 않아 외래키·컬럼 정합성은 확인 불가. 실제 테스트 실행 결과도 확인되지 않음.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/java/com/youthguide/api/home/service/CertificateRecommendService.java), [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CertificateRecommendQueryRepository.java), [youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/java/com/youthguide/api/home/domain/RecommendReason.java), [youth-guide-api/src/main/resources/db/migration/V15__create_ncs_certificate_mapping.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/main/resources/db/migration/V15__create_ncs_certificate_mapping.sql), [youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/c5b09427a72fdf86ddd0c4feefed2193ac0de303/youth-guide-api/src/test/java/com/youthguide/api/home/service/CertificateRecommendServiceTest.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
