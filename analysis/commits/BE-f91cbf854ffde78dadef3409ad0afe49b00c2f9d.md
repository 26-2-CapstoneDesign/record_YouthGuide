# Merge remote-tracking branch 'origin/develop' into feature-12-03-acquired-certificate

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-08 21:27 KST (`2026-11-08T12:27:06Z`)
- 커밋 시각: 2026-11-08 21:27 KST (`2026-11-08T12:27:06Z`)
- 커미터: eoyan
- 원본: [커밋 `f91cbf854ffde78dadef3409ad0afe49b00c2f9d`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/f91cbf854ffde78dadef3409ad0afe49b00c2f9d)

## 변경 파일

- `M` [.github/workflows/deploy.yml](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f91cbf854ffde78dadef3409ad0afe49b00c2f9d/.github/workflows/deploy.yml)
- `A` [youth-guide-api/src/main/resources/db/migration/V13__add_certificate_acquired_on.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f91cbf854ffde78dadef3409ad0afe49b00c2f9d/youth-guide-api/src/main/resources/db/migration/V13__add_certificate_acquired_on.sql)

**왜**: 커밋 메시지·본문에 목적이 명시되지 않아 동기 근거 부족. 마이그레이션 주석상 자격증 취득일(acquired_on) 추가가 목적으로 보이나 PR 본문 근거는 없음.

**무엇을**: 배포 워크플로에 latest 태그 부여 단계 추가. member_certificate_holding 테이블에 NULL 허용 acquired_on DATE 컬럼을 추가하는 V13 마이그레이션 신규 작성.

**어떻게**: deploy.yml은 pull 후 sha 이미지를 latest로 태깅해 compose up에 사용. V13은 기존 행 호환을 위해 NULL 허용으로 컬럼만 추가하며 엔티티·API 연결 코드는 diff에 없어 확인 불가. 병합 커밋으로 충돌 해결 내역은 diff에 드러나지 않음.

- 근거 파일: [.github/workflows/deploy.yml](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f91cbf854ffde78dadef3409ad0afe49b00c2f9d/.github/workflows/deploy.yml), [youth-guide-api/src/main/resources/db/migration/V13__add_certificate_acquired_on.sql](https://github.com/26-2-CapstoneDesign/BackEnd/blob/f91cbf854ffde78dadef3409ad0afe49b00c2f9d/youth-guide-api/src/main/resources/db/migration/V13__add_certificate_acquired_on.sql)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
