# feat: 프로필 이미지 주소가 있으면 사진을 보여 주고 실패하면 기본 마스코트로 돌아간다.

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-27 04:43 KST (`2026-11-26T19:43:50Z`)
- 커밋 시각: 2026-11-27 04:43 KST (`2026-11-26T19:43:50Z`)
- 커미터: eoyan
- 원본: [커밋 `75d4d10fa6fafa1b28b8eccd815a4e73f91a6dba`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/75d4d10fa6fafa1b28b8eccd815a4e73f91a6dba)

## 변경 파일

- `M` [youth_guide/src/components/ProfileAvatar.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/75d4d10fa6fafa1b28b8eccd815a4e73f91a6dba/youth_guide/src/components/ProfileAvatar.jsx)

**왜**: 프로필 사진이 있으면 보여 주고, 이미지를 불러오지 못하면 기본 마스코트로 대체하려는 목적으로 보인다. 사진 주소 변경 시 실패 상태를 초기화하는 처리도 포함된다.

**무엇을**: ProfileAvatar에 imageUrl prop을 추가해 사진 표시 분기를 만들고, 로드 실패 상태(imageFailed)를 두어 onError 시 마스코트 렌더링으로 돌아가도록 했다. useEffect로 imageUrl 변경 시 실패 상태를 리셋한다.

**어떻게**: imageUrl이 있고 실패하지 않았으면 img 요소를 렌더링하고, 아니면 기존 마스코트 로직으로 진행한다. 기존 호출부는 imageUrl을 넘기지 않으므로 동작이 유지된다. 이미지 주소가 바뀌면 재시도된다. 호출부와 CSS 연동은 diff에 없어 확인할 수 없다.

- 근거 파일: [youth_guide/src/components/ProfileAvatar.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/75d4d10fa6fafa1b28b8eccd815a4e73f91a6dba/youth_guide/src/components/ProfileAvatar.jsx)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
