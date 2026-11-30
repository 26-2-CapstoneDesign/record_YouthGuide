# Merge pull request #45 from 26-2-CapstoneDesign/feature-07-07-mypage-jobs

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-18 15:11 KST (`2026-11-18T15:11:41+09:00`)
- 커밋 시각: 2026-11-18 15:11 KST (`2026-11-18T15:11:41+09:00`)
- 커미터: GitHub
- 원본: [커밋 `cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b)

## 변경 파일

- `A` [youth_guide/src/data/mypageJobMock.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b/youth_guide/src/data/mypageJobMock.js)
- `M` [youth_guide/src/pages/mypage/MyPage.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b/youth_guide/src/pages/mypage/MyPage.jsx)
- `M` [youth_guide/src/styles/MyPage.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b/youth_guide/src/styles/MyPage.css)

**왜**: 마이페이지에 직무 정보를 보여줄 필요가 있으나, 운영 NCS 직무 분류 API가 아직 반영되지 않아 화면 단계로 진행한 것으로 보임. 근거는 코드 주석(WBS 07.07, JOB-01~04 TODO)에 한정됨.

**무엇을**: mypageJobMock.js에 현재·관심 직무 예시 데이터를 추가하고, MyPage.jsx에 '나의 직무' 섹션(현재/관심 그룹, 직무 빼기 기능)과 MyPage.css 스타일을 추가. 섹션 번호와 메뉴 항목도 함께 조정.

**어떻게**: 직무 목록은 useState로 관리되어 빼기 시 로컬 상태만 변경되며 서버 저장은 없음(TODO 명시). 기존 자격증 섹션 번호가 03·04·05로 밀림. diff 전체가 제공되어 코드 동작은 확인 가능하나 실제 렌더링·빌드 결과는 확인하지 않음.

- 근거 파일: [youth_guide/src/data/mypageJobMock.js](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b/youth_guide/src/data/mypageJobMock.js), [youth_guide/src/pages/mypage/MyPage.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b/youth_guide/src/pages/mypage/MyPage.jsx), [youth_guide/src/styles/MyPage.css](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/cfa6711fb6a767b5dd2c3acc6d904affd4e44a9b/youth_guide/src/styles/MyPage.css)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
