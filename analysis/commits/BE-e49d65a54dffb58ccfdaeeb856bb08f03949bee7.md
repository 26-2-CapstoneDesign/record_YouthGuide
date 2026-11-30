# 13.15 : 커뮤니티 전체 차단 수정 스펙

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [upbit123](../people/e18eadd07160.md)
- 작성 시각: 2026-11-15 14:24 KST (`2026-11-15T14:24:49+09:00`)
- 커밋 시각: 2026-11-15 14:24 KST (`2026-11-15T14:24:49+09:00`)
- 커미터: upbit123
- 원본: [커밋 `e49d65a54dffb58ccfdaeeb856bb08f03949bee7`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/e49d65a54dffb58ccfdaeeb856bb08f03949bee7)

## 변경 파일

- `A` [youth-guide-api/docs/SPEC-13-15-FIX-COMMUNITY-FULL-BLOCK.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e49d65a54dffb58ccfdaeeb856bb08f03949bee7/youth-guide-api/docs/SPEC-13-15-FIX-COMMUNITY-FULL-BLOCK.md)

**왜**: 동기 근거: 11/7 회의 결정 '회원 정지 시 커뮤니티 전체 차단'과 현재 작성만 막는 차이. 문서 §1·§2에 근거가 명시됨.

**무엇을**: 제한 회원의 커뮤니티 쓰기 요청(게시글·댓글 수정·삭제, 좋아요, 신고 등) 7개 진입점에 CommunityWriteGuard 호출을 추가하는 스펙 문서 신규 작성.

**어떻게**: 문서 기준 서비스 메서드 첫 줄에서 가드를 호출하는 설계이며 실제 코드 변경은 diff에 없어 동작은 확인 불가. 문서상 review 패키지 메서드 수정이 포함되나 본 diff는 문서 1개뿐이라 구현 검증 불가.

- 근거 파일: [youth-guide-api/docs/SPEC-13-15-FIX-COMMUNITY-FULL-BLOCK.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/e49d65a54dffb58ccfdaeeb856bb08f03949bee7/youth-guide-api/docs/SPEC-13-15-FIX-COMMUNITY-FULL-BLOCK.md)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
