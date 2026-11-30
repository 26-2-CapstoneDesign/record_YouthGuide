# PR #2: PR 템플릿 적용

- 저장소: FrontEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-09-28 17:51 KST
- 병합 시각: 2026-09-28 17:52 KST
- 대상 브랜치: `develop`
- 원본: [PR #2](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/2)

**왜**: PR 본문이 비어 있고 제목 외 동기 근거 부족. 다만 PR 템플릿 파일 추가는 작업 흐름 표준화 목적으로 보임.

**무엇을**: PR 템플릿(.github/PULL_REQUEST_TEMPLATE.md)을 새로 추가해 개요·관련 이슈·작업 내용·테스트 방법·체크리스트 섹션을 정의. youth_guide/.gitignore를 삭제해 해당 디렉터리의 Vite 기본 ignore 규칙이 제거됨.

**어떻게**: 템플릿은 PR 작성 시 자동 적용되는 마크다운 구조로 코드 동작 영향 없음. .gitignore 삭제로 node_modules, dist, 로그, 에디터 파일이 git 추적 대상이 될 수 있어 상위 설정 유무는 diff만으로 확인 불가. 의도 여부 검토 필요.

## 근거

- [.github/PULL_REQUEST_TEMPLATE.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6edd31554ee479000d86d8acbc63599c11ea85e0/.github/PULL_REQUEST_TEMPLATE.md)
- [youth_guide/.gitignore](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/6edd31554ee479000d86d8acbc63599c11ea85e0/youth_guide/.gitignore)

## 연결된 커밋

- [chore: PR 템플릿 추가](../commits/FE-fde454861cf0b1323b5e9ca487341044286edc41.md)
- [chore: youth_guide/.gitignore 제거 (루트 .gitignore로 통합)](../commits/FE-6edd31554ee479000d86d8acbc63599c11ea85e0.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
