# PR #1: youth_guide 프로젝트 추가

- 저장소: FrontEnd
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 생성 시각: 2026-09-28 05:07 KST
- 병합 시각: 2026-09-28 05:07 KST
- 대상 브랜치: `develop`
- 원본: [PR #1](https://github.com/26-2-CapstoneDesign/FrontEnd/pull/1)

**왜**: PR 본문이 비어 있고 커밋 메시지도 없어 도입 목적을 확인할 근거가 부족하다. 다만 신규 프로젝트 추가 PR로 보이며 구체적 문제 설명은 확인되지 않아 동기 근거 부족.

**무엇을**: Vite+React 기반 youth_guide 프로젝트 전체를 신규 추가함. 설정 파일(.gitignore, .oxlintrc.json, vite.config.js, package.json), 진입점(index.html, main.jsx, App.jsx), 페이지(Home, Login, SignUp, ReviewList, ReviewDetail, ReviewWrite, CertificationDetail), 공통 Layout, 스타일과 에셋이 포함됨.

**어떻게**: package.json 기준 React 19, react-router-dom 기반 라우팅, Vite 빌드, Oxlint 린트 구성. diff는 일부만 제공되어 페이지 내부 로직, 인증 처리, 데이터 연동 방식은 확인 불가. 실행이나 빌드 결과도 검증되지 않음.

## 근거

- [youth_guide/package.json](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/package.json)
- [youth_guide/vite.config.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/vite.config.js)
- [youth_guide/.oxlintrc.json](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/.oxlintrc.json)
- [youth_guide/src/main.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/src/main.jsx)
- [youth_guide/src/App.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/src/App.jsx)
- [youth_guide/src/components/Layout.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/src/components/Layout.jsx)
- [youth_guide/src/pages/Home.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/src/pages/Home.jsx)
- [youth_guide/src/pages/Login.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/src/pages/Login.jsx)
- [youth_guide/src/pages/ReviewList.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/b682110ff0e4f2023e7d6102e86e9f3fc80593de/youth_guide/src/pages/ReviewList.jsx)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

## 연결된 커밋

- [youth_guide 프로젝트 추가](../commits/FE-b682110ff0e4f2023e7d6102e86e9f3fc80593de.md)

분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.
