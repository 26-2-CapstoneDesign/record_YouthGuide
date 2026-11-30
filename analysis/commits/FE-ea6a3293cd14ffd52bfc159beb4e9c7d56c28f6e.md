# feat: update branding header and login UI

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [KimJungbin](../people/3ad0ae45eff4.md)
- 작성 시각: 2026-10-25 15:34 KST (`2026-10-25T15:34:26+09:00`)
- 커밋 시각: 2026-10-25 15:34 KST (`2026-10-25T15:34:26+09:00`)
- 커미터: KimJungbin
- 원본: [커밋 `ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e)

## 변경 파일

- `M` [ai_team_docs/docs/CURRENT_STATE.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/ai_team_docs/docs/CURRENT_STATE.md)
- `A` [ai_team_docs/docs/worklogs/brand-logo-001__jb__20261024T054658Z.md](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/ai_team_docs/docs/worklogs/brand-logo-001__jb__20261024T054658Z.md)
- `M` [youth_guide/index.html](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/index.html)
- `A` [youth_guide/public/logo.png](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/public/logo.png)
- `M` [youth_guide/src/components/Header.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/components/Header.jsx)
- `M` [youth_guide/src/pages/auth/Login.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/pages/auth/Login.jsx)
- `M` [youth_guide/src/styles/Header.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/styles/Header.css)
- `M` [youth_guide/src/styles/Login.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/styles/Login.css)

**왜**: 파비콘이 SVG 텍스트만 있고 헤더·로그인 제목에 브랜드 로고가 없어 첨부 로고를 공통 표시하려는 목적이 PR 본문과 worklog에 드러남.

**무엇을**: 첨부 로고를 public/logo.png로 추가하고 헤더 로고 링크, 로그인 제목 앞, 파비콘 링크에 연결함. 작성자(jb)가 Header.jsx·Login.jsx·CSS에 img 요소와 스타일을 직접 추가함.

**어떻게**: 헤더는 img.header-logo-mark를 flex 정렬로 텍스트 옆에 배치하고 로그인 제목도 flex 중앙 정렬로 로고를 넣음. 파비콘은 image/png logo.png로 교체. 헤더 높이 유지 여부는 worklog 기록이며 diff만으로는 검증 불가.

- 근거 파일: [youth_guide/src/components/Header.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/components/Header.jsx), [youth_guide/src/pages/auth/Login.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/pages/auth/Login.jsx), [youth_guide/src/styles/Header.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/styles/Header.css), [youth_guide/src/styles/Login.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/src/styles/Login.css), [youth_guide/index.html](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/index.html), [youth_guide/public/logo.png](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ea6a3293cd14ffd52bfc159beb4e9c7d56c28f6e/youth_guide/public/logo.png)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
