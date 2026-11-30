# PR #2: feat: Certificate 엔티티 추가

- 저장소: BackEnd
- 작성자: [hyelin93](../people/596e11d9245e.md)
- 생성 시각: 2026-10-10 11:38 KST
- 병합 시각: 2026-10-10 11:43 KST
- 대상 브랜치: `develop`
- 원본: [PR #2](https://github.com/26-2-CapstoneDesign/BackEnd/pull/2)

**왜**: PR 본문에 따르면 자격증 목록·검색 API(WBS 04-01)의 선행 작업이며, 시험후기 등 다른 기능에서 참조할 수 있도록 엔티티를 먼저 분리해 올리는 목적이다.

**무엇을**: Certificate 엔티티를 신규 추가했다. certificate 테이블과 1:1 매핑되며 id(IDENTITY), displayName 필드를 갖고, created_at·updated_at은 insertable/updatable=false로 읽기 전용이다. displayName만 받는 생성자를 제공한다.

**어떻게**: JPA 어노테이션으로 DB 컬럼을 매핑하고 DB 구조 변경은 없다. 기동 오류 없음만 확인 계획이며 조회 매핑 검증은 목록 API PR에서 진행 예정이라 실제 매핑 동작은 이 diff만으로 확정할 수 없다. 응답 DTO 분리 등 사용 규칙은 리뷰어 안내에 따른다.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/Certificate.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/2b626c1ff33149f72fa22b9c17a6ef09f1604f6a/youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/Certificate.java)

## 연결된 커밋

- [feat: Certificate 엔티티 추가](../commits/BE-2b626c1ff33149f72fa22b9c17a6ef09f1604f6a.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
