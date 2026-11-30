# refactor: Header의 로그인 상태를 props로 전달 받도록 변경

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-10-09 04:23 KST (`2026-10-09T04:23:02+09:00`)
- 커밋 시각: 2026-10-09 04:23 KST (`2026-10-09T04:23:02+09:00`)
- 커미터: eoyan
- 원본: [커밋 `f0a968cdca52cc567e59cdd8dd2c2fe98c0a8e2f`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/f0a968cdca52cc567e59cdd8dd2c2fe98c0a8e2f)

## 변경 파일

- `M` [youth_guide/src/components/Header.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/f0a968cdca52cc567e59cdd8dd2c2fe98c0a8e2f/youth_guide/src/components/Header.jsx)

**왜**: Header가 목 로그인 상태(sessionStorage·URL 파라미터)와 로그아웃 처리를 내부에서 직접 관리하던 구조를 바꿀 근거로, 로그인 상태를 외부에서 주입받게 하려는 목적이 보이나 PR 본문·맥락이 없어 명시된 동기는 동기 근거 부족.

**무엇을**: Header.jsx에서 MOCK_USER·getMockCurrentUser·handleLogout 및 useNavigate/useState 기반 currentUser 상태를 제거하고, currentUser와 onLogout을 props(기본값 null, onLogout)로 받도록 변경했다.

**어떻게**: ProfileMenu에 props로 전달된 currentUser와 onLogout이 그대로 연결된다. 로그아웃 시 navigate('/') 이동과 sessionStorage 정리 로직이 Header에서 사라져 호출 측이 이를 처리해야 한다. onLogout이 미전달되면 undefined가 전달되므로 호출부 확인이 필요하다. 호출부 diff가 없어 실제 영향 범위는 확인 불가.

- 근거 파일: [youth_guide/src/components/Header.jsx](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/f0a968cdca52cc567e59cdd8dd2c2fe98c0a8e2f/youth_guide/src/components/Header.jsx)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
