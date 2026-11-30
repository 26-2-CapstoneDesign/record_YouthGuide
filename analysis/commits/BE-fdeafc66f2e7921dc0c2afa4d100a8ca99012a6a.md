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

**왜**: 회원 탈퇴(WBS 12.07) 시 약관 초안 제12조에서 지우기로 한 프로필 사진과 시험 후기의 작성 당시 연령대를 함께 지우기 위함. 동기 근거: 약관 초안 제12조 언급은 있으나 PR 본문 외 세부 근거는 부족.

**무엇을**: MemberWithdrawalRepository의 삭제 대상 테이블 목록에 member_profile_image를 추가하고, 탈퇴 회원이 쓴 글의 author_age_band를 NULL로 바꾸되 updated_at은 자기 값으로 유지하도록 SQL을 추가. 테스트에서 사진 삭제, 타 회원 사진 유지, 연령대만 지우고 수정일 유지 여부를 검증.

**어떻게**: deleteMemberData가 표 기반 삭제 후 community_post에 UPDATE를 실행하며, updated_at = updated_at으로 수정일 갱신을 막음. clearAuthorAgeBand와 동일한 패턴. 다른 회원 글(post 10)은 연령대가 유지됨을 테스트가 확인. diff 전체가 제공되어 한계는 없음.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/user/repository/MemberWithdrawalRepository.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a/youth-guide-api/src/main/java/com/youthguide/api/user/repository/MemberWithdrawalRepository.java), [youth-guide-api/src/test/java/com/youthguide/api/user/repository/MemberWithdrawalMySqlTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/fdeafc66f2e7921dc0c2afa4d100a8ca99012a6a/youth-guide-api/src/test/java/com/youthguide/api/user/repository/MemberWithdrawalMySqlTest.java)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
