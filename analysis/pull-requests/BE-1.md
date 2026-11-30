# PR #1: feat: 회원가입/중복확인/로그인/로그아웃/내 정보 API 구현 (세션 방식)

- 저장소: BackEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-10-10 11:06 KST
- 병합 시각: 2026-10-10 11:10 KST
- 대상 브랜치: `develop`
- 원본: [PR #1](https://github.com/26-2-CapstoneDesign/BackEnd/pull/1)

**왜**: 회원가입·로그인 API 구현 필요성(WBS 06.01, 06.02, 06.04). PR 본문에 근거 명시. 인증 방식 확정(G01)은 팀 결정 전이라 세션으로 구현한 상태.

**무엇을**: POST /members 가입, GET /members/availability 중복확인, POST /auth/login·logout, GET /me 및 Security 설정(세션, remember-me 14일, CSRF 쿠키, CORS), Member/MemberPassword 엔티티, 단위 테스트 24개를 추가했다.

**어떻게**: SecurityConfig가 공개 경로를 permitAll하고 나머지는 인증을 요구한다. 비밀번호는 bcrypt 해시로 저장한다. 제공된 diff는 일부라 서비스·컨트롤러 구현 전체는 확인 불가. 로컬 빌드·DB 실행 결과는 PR 본문과 worklog에만 근거가 있음.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/controller/AuthController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/main/java/com/youthguide/api/user/controller/AuthController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/controller/MemberController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/main/java/com/youthguide/api/user/controller/MemberController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/controller/MeController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/main/java/com/youthguide/api/user/controller/MeController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/service/MemberService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/main/java/com/youthguide/api/user/service/MemberService.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/domain/MemberInputPolicy.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/main/java/com/youthguide/api/user/domain/MemberInputPolicy.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/dto/LoginRequest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/main/java/com/youthguide/api/user/dto/LoginRequest.java)
- [youth-guide-api/src/test/java/com/youthguide/api/user/service/MemberServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/test/java/com/youthguide/api/user/service/MemberServiceTest.java)
- [youth-guide-api/src/test/java/com/youthguide/api/user/domain/MemberInputPolicyTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/7ffbf6f12741e386910de8491e6162aa528701cd/youth-guide-api/src/test/java/com/youthguide/api/user/domain/MemberInputPolicyTest.java)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [feat: 회원가입/중복확인/로그인/로그아웃/내 정보 API 구현 (세션 방식)](../commits/BE-7ffbf6f12741e386910de8491e6162aa528701cd.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
