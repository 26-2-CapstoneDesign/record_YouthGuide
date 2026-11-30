# feat: 홈 캘린더 특정 회차 숨김 API

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [ta4oozlp719](../people/596e11d9245e.md)
- 작성 시각: 2026-10-28 01:03 KST (`2026-10-28T01:03:01+09:00`)
- 커밋 시각: 2026-10-28 01:03 KST (`2026-10-28T01:03:01+09:00`)
- 커미터: ta4oozlp719
- 원본: [커밋 `8b07585df31ecb8b902bcfa4aea0abb514c3a49f`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/8b07585df31ecb8b902bcfa4aea0abb514c3a49f)

## 변경 파일

- `M` [youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberExamSessionExclusion.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberExamSessionExclusion.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberExamSessionExclusionId.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberExamSessionExclusionId.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/dto/CalendarResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/dto/CalendarResponse.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/MemberExamSessionExclusionRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/repository/MemberExamSessionExclusionRepository.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/repository/projection/CalendarEventProjection.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/repository/projection/CalendarEventProjection.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarExclusionService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarExclusionService.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarExclusionServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarExclusionServiceTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/test/java/com/youthguide/api/home/service/CalendarServiceTest.java)

**왜**: 홈 캘린더에서 사용자가 특정 시험 회차를 숨길 수 있도록 하는 기능이 필요해 보인다. PR 본문이 없어 구체적인 요구 배경은 확인되지 않음. 동기 근거 부족 부분 있음.

**무엇을**: 회원별 시험 회차 제외(exclusion) 엔티티·복합키·리포지토리·서비스·PUT/DELETE 엔드포인트를 추가하고, 캘린더 응답에 examSessionId를 포함했다. 작성자는 캘린더 조회 응답 확장과 숨김/보임 API를 구현했다.

**어떻게**: 숨김은 존재 확인 후 중복이면 무시, 아니면 저장하며 보임은 deleteById를 호출한다. 그러나 CalendarQueryRepository에 certificateName 컬럼이 중복 추가되어 쿼리 오류 가능성이 있고, 캘린더 조회가 제외 목록을 필터링하지 않아 숨김 효과가 반영되지 않는다. diff 일부(쿼리 전체, 나머지 파일)만 확인되어 한계가 있다.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/repository/CalendarQueryRepository.java), [youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarExclusionService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarExclusionService.java), [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java), [youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberExamSessionExclusion.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/8b07585df31ecb8b902bcfa4aea0abb514c3a49f/youth-guide-api/src/main/java/com/youthguide/api/home/domain/MemberExamSessionExclusion.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
