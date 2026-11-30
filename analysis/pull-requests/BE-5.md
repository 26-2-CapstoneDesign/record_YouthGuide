# PR #5: 이메일 인증,이름/성별/생년월일 저장 추가, 비밀번호 규칙 디자인 기준으로 변경 (WBS 06.03 일부, 약관 제외)

- 저장소: BackEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-10-10 21:57 KST
- 병합 시각: 2026-10-10 22:15 KST
- 대상 브랜치: `develop`
- 원본: [PR #5](https://github.com/26-2-CapstoneDesign/BackEnd/pull/5)

**왜**: 회원가입 화면 디자인에 맞춘 비밀번호 규칙 변경, 이메일 인증 후에만 가입, 이름·성별·생년월일 저장 등 06.03 범위 구현이 목적으로 PR 본문에 명시됨. 약관 동의는 회의 전이라 제외.

**무엇을**: 이메일 인증 API(세션 저장, 개발 시 콘솔 출력)와 MEM-01 가입 흐름 변경, 성별 enum·입력 정책 추가, 비밀번호 규칙을 영문·숫자·특수문자 모두 포함으로 수정, 메일 의존성 추가, 관련 오류 코드 및 보안 설정 추가.

**어떻게**: MemberInputPolicy.isValidPassword에서 3종 중 3가지 조건을 영문·숫자·특수문자 각 1개 이상으로 바꿨고, SignupRequest 및 signup 컨트롤러가 세션의 인증 키를 확인해 가입을 허용한다. diff 일부만 제공되어 MemberService 저장 로직, EmailVerificationService 구현, 테스트 결과는 확인 불가.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/user/domain/MemberInputPolicy.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/4e26f764c5c454dd030eaaba80015c73b0a7c834/youth-guide-api/src/main/java/com/youthguide/api/user/domain/MemberInputPolicy.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/controller/MemberController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/4e26f764c5c454dd030eaaba80015c73b0a7c834/youth-guide-api/src/main/java/com/youthguide/api/user/controller/MemberController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/controller/EmailVerificationController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/4e26f764c5c454dd030eaaba80015c73b0a7c834/youth-guide-api/src/main/java/com/youthguide/api/user/controller/EmailVerificationController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/4e26f764c5c454dd030eaaba80015c73b0a7c834/youth-guide-api/src/main/java/com/youthguide/api/global/config/SecurityConfig.java)
- [youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/4e26f764c5c454dd030eaaba80015c73b0a7c834/youth-guide-api/src/main/java/com/youthguide/api/global/exception/ErrorCode.java)
- [youth-guide-api/src/main/java/com/youthguide/api/user/domain/Gender.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/4e26f764c5c454dd030eaaba80015c73b0a7c834/youth-guide-api/src/main/java/com/youthguide/api/user/domain/Gender.java)
- [youth-guide-api/build.gradle](https://github.com/26-2-CapstoneDesign/BackEnd/blob/4e26f764c5c454dd030eaaba80015c73b0a7c834/youth-guide-api/build.gradle)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [feat: 이메일 인증,이름/성별/생년월일 저장 추가, 비밀번호 규칙 디자인 기준으로 변경 (WBS 06.03 일부, 약관 제외)](../commits/BE-be7b5b2d6140eeaf3c2085e2ad1b024960652d1a.md)
- [Merge branch 'develop' into feature-06-01-to-04-member-auth](../commits/BE-4e26f764c5c454dd030eaaba80015c73b0a7c834.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
