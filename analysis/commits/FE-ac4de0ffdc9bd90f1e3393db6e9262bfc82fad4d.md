# Merge pull request #23 from 26-2-CapstoneDesign/vercel

- 저장소: [FrontEnd](https://github.com/26-2-CapstoneDesign/FrontEnd)
- 작성자: [eoyan](../people/246b1d12d2ef.md)
- 작성 시각: 2026-11-08 19:43 KST (`2026-11-08T19:43:15+09:00`)
- 커밋 시각: 2026-11-08 19:43 KST (`2026-11-08T19:43:15+09:00`)
- 커미터: GitHub
- 원본: [커밋 `ac4de0ffdc9bd90f1e3393db6e9262bfc82fad4d`](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/ac4de0ffdc9bd90f1e3393db6e9262bfc82fad4d)

## 변경 파일

- `M` [youth_guide/vercel.json](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ac4de0ffdc9bd90f1e3393db6e9262bfc82fad4d/youth_guide/vercel.json)

**왜**: PR 본문과 커밋에 구체적 동기 근거 부족. 다만 기존 placeholder(BACKEND_DOMAIN_TO_REPLACE)를 실제 백엔드 주소로 교체하려는 목적으로 보임.

**무엇을**: youth_guide/vercel.json의 /api rewrite destination을 placeholder에서 http://20.196.81.125/api/:path*로 변경. 단일 설정 파일의 한 줄 수정.

**어떻게**: Vercel이 /api 요청을 해당 IP 백엔드로 프록시. HTTP(비TLS) 주소이며 IP 직접 지정이라 HTTPS 혼합 콘텐츠·도메인 변경 시 취약. 배포 동작은 diff만으로 확인 불가.

- 근거 파일: [youth_guide/vercel.json](https://github.com/26-2-CapstoneDesign/FrontEnd/blob/ac4de0ffdc9bd90f1e3393db6e9262bfc82fad4d/youth_guide/vercel.json)

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
