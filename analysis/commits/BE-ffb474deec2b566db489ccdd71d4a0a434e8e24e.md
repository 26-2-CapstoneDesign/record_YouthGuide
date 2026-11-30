# feat: 홈 캘린더 가까운 일정 조회 API 추가

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [ta4oozlp719](../people/596e11d9245e.md)
- 작성 시각: 2026-10-29 22:31 KST (`2026-10-29T22:31:10+09:00`)
- 커밋 시각: 2026-10-29 22:31 KST (`2026-10-29T22:31:10+09:00`)
- 커미터: ta4oozlp719
- 원본: [커밋 `ffb474deec2b566db489ccdd71d4a0a434e8e24e`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/ffb474deec2b566db489ccdd71d4a0a434e8e24e)

## 변경 파일

- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ffb474deec2b566db489ccdd71d4a0a434e8e24e/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/home/dto/UpcomingScheduleResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ffb474deec2b566db489ccdd71d4a0a434e8e24e/youth-guide-api/src/main/java/com/youthguide/api/home/dto/UpcomingScheduleResponse.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ffb474deec2b566db489ccdd71d4a0a434e8e24e/youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java)

**왜**: 동기 근거 부족. 커밋 제목 'feat: 홈 캘린더 가까운 일정 조회 API 추가'만 있고 본문이 없어 문제 배경은 확인되지 않음.

**무엇을**: 홈 캘린더에 가까운 일정 목록을 반환하는 GET /upcoming 엔드포인트, UpcomingScheduleResponse DTO, CalendarService.getUpcomingSchedules가 추가됨. 오늘부터 90일 범위의 일정을 limit(1~20)만큼 잘라 D-day·진행 여부와 함께 반환.

**어떻게**: 컨트롤러가 LoginMember의 memberId와 서울 기준 오늘 날짜를 서비스에 전달하고, 서비스는 findEventsInRange 결과를 limit 처리 후 변환. 종료일 null이면 시작일로 대체, D-day는 0 이하로 클램프, inProgress는 시작일이 오늘 이전 또는 당일일 때 true. 리포지토리 쿼리 구현과 정렬 보장은 diff에 없어 확인 불가.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ffb474deec2b566db489ccdd71d4a0a434e8e24e/youth-guide-api/src/main/java/com/youthguide/api/home/controller/CalendarController.java), [youth-guide-api/src/main/java/com/youthguide/api/home/dto/UpcomingScheduleResponse.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ffb474deec2b566db489ccdd71d4a0a434e8e24e/youth-guide-api/src/main/java/com/youthguide/api/home/dto/UpcomingScheduleResponse.java), [youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/ffb474deec2b566db489ccdd71d4a0a434e8e24e/youth-guide-api/src/main/java/com/youthguide/api/home/service/CalendarService.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
