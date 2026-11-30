# 13.14 : ErrorCode.MEMBER_NOT_FOUND 추가

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-07 00:37 KST (`2026-11-07T00:37:03+09:00`)
- 커밋 시각: 2026-11-07 00:37 KST (`2026-11-07T00:37:03+09:00`)
- 커미터: upbit123
- 원본: [커밋 `9ae1c302956f49fea364dbfd14fd311a9bceebd6`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/9ae1c302956f49fea364dbfd14fd311a9bceebd6)

## 변경 파일

- `M` [youth-guide-api/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/docs/CURRENT_STATE.md)
- `M` [youth-guide-api/docs/FEATURE_STATUS.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/docs/FEATURE_STATUS.md)
- `M` [youth-guide-api/docs/features/WBS-13-14-MEMBERS-READ.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/docs/features/WBS-13-14-MEMBERS-READ.md)
- `M` [youth-guide-api/docs/worklogs/WBS-13-14-MEMBERS-READ__claude-fable__20261106T075033Z.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/docs/worklogs/WBS-13-14-MEMBERS-READ__claude-fable__20261106T075033Z.md)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/global/exception/ErrorCodeTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/src/test/java/com/youthguide/api/global/exception/ErrorCodeTest.java)
- `M` [youth-guide-api/tasks/todo.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/tasks/todo.md)

**왜**: 관리자 회원 조회(13.14)·이용 제한(13.15)에서 존재하지 않는 회원을 404로 응답할 코드가 필요하다는 PRD-ADMIN §4.2 요구와 승인 채팅 근거가 있다.

**무엇을**: ErrorCode에 MEMBER_NOT_FOUND(404, '회원을 찾을 수 없습니다.')를 추가하고 ErrorCodeTest로 상태·메시지 계약을 고정했다. 작성자가 직접 추가한 코드와 테스트다.

**어떻게**: enum 상수 추가만이며 기존 상수 동작은 바뀌지 않는다. 실제 조회 서비스·컨트롤러가 이 코드를 던지는지는 diff 범위 밖이라 확인되지 않는다. 전체 빌드 1건 실패는 기록상 DB_URL 부재의 환경 의존 실패다.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java), [youth-guide-api/src/test/java/com/youthguide/api/global/exception/ErrorCodeTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/9ae1c302956f49fea364dbfd14fd311a9bceebd6/youth-guide-api/src/test/java/com/youthguide/api/global/exception/ErrorCodeTest.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
