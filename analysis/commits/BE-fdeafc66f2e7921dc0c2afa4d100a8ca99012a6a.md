# 12.07 : 회원 탈퇴 시 프로필 사진 삭제·시험 후기 연령대 지우기 연결

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-27 03:48 KST (`2026-11-27T03:48:01+09:00`)
- 커밋 시각: 2026-11-27 03:48 KST (`2026-11-27T03:48:01+09:00`)
- 커미터: eoyan
- 원본: [커밋 `fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a)

## 변경 파일

- `M` [youth-guide-api/src/main/java/com/youthguide/api/user/repository/MemberWithdrawalRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a/youth-guide-api/src/main/java/com/youthguide/api/user/repository/MemberWithdrawalRepository.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/user/repository/MemberWithdrawalMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a/youth-guide-api/src/test/java/com/youthguide/api/user/repository/MemberWithdrawalMySqlTest.java)

## AI 분석

- 작업: 회원 탈퇴 시 member_profile_image 행을 지우고, 탈퇴 회원이 쓴 community_post의 author_age_band를 NULL로 바꾸며 updated_at은 유지하도록 MemberWithdrawalRepository를 수정했다. 테스트 시드와 검증 케이스도 함께 추가했다.
- 코드상 기여: diff 기준으로 해당 커밋 작성자가 탈퇴 삭제 목록 상수와 deleteMemberData 로직, MySQL 테스트를 변경했다. 동기나 리뷰 여부는 diff에서 확인되지 않는다.
- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/user/repository/MemberWithdrawalRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a/youth-guide-api/src/main/java/com/youthguide/api/user/repository/MemberWithdrawalRepository.java), [youth-guide-api/src/test/java/com/youthguide/api/user/repository/MemberWithdrawalMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a/youth-guide-api/src/test/java/com/youthguide/api/user/repository/MemberWithdrawalMySqlTest.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
