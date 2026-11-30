# PR #3: feat: Q-Net 자격증·시험일정 동기화 및 상세/검색 API

- 저장소: BackEnd
- 작성자: [hyelin93](../people/596e11d9245e.md)
- 생성 시각: 2026-10-10 18:09 KST
- 병합 시각: 2026-10-10 18:26 KST
- 대상 브랜치: `develop`
- 원본: [PR #3](https://github.com/26-2-CapstoneDesign/BackEnd/pull/3)

**왜**: Q-Net 공공 API의 자격증 목록·시험일정을 DB에 동기화하고 조회 API를 제공하기 위함. WBS 04-01, 04-02 요구사항과 실데이터 연동이 목적으로 PR 본문에 명시됨.

**무엇을**: Q-Net 종목 목록을 certificate/certificate_source_key로, 시험일정을 exam_session/exam_event/exam_event_revision으로 동기화하고 목록·검색·상세 조회 API 및 dev 동기화 엔드포인트를 추가. 출처 추적용 global/ingest 엔티티도 신설.

**어떻게**: Certificate.of/rename, CertificateSourceKey.link 등 도메인 메서드로 생성·갱신하며 ImportRunRecorder는 REQUIRES_NEW로 이력을 남김. 일정은 등급 기준으로 연결하고 dryRun 기본값 true. diff가 일부만 제공되어 서비스 구현과 쿼리 로직은 확인 불가.

## 근거

- [youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/Certificate.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/95f64f9b326ad71b62160c8ae06f1238f19e2aca/youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/Certificate.java)
- [youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/CertificateSourceKey.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/95f64f9b326ad71b62160c8ae06f1238f19e2aca/youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/CertificateSourceKey.java)
- [youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/ExamEventRevision.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/95f64f9b326ad71b62160c8ae06f1238f19e2aca/youth-guide-api/src/main/java/com/youthguide/api/certificate/domain/ExamEventRevision.java)
- [youth-guide-api/src/main/java/com/youthguide/api/certificate/controller/AdminSyncController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/95f64f9b326ad71b62160c8ae06f1238f19e2aca/youth-guide-api/src/main/java/com/youthguide/api/certificate/controller/AdminSyncController.java)
- [youth-guide-api/src/main/java/com/youthguide/api/certificate/controller/CertificateQueryController.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/95f64f9b326ad71b62160c8ae06f1238f19e2aca/youth-guide-api/src/main/java/com/youthguide/api/certificate/controller/CertificateQueryController.java)
- [youth-guide-api/.gitignore](https://github.com/26-2-CapstoneDesign/BackEnd/blob/95f64f9b326ad71b62160c8ae06f1238f19e2aca/youth-guide-api/.gitignore)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [feat: Q-Net 자격증·시험일정 동기화 및 상세/검색 API](../commits/BE-8d0e109ea99293c68c4327b25cde706783e32af8.md)
- [merge: develop 반영 (SecurityConfig·application.yaml 충돌 해결)](../commits/BE-95f64f9b326ad71b62160c8ae06f1238f19e2aca.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
