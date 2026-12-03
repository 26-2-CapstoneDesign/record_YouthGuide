# WBS 09.02·09.03 시험 후기 본문 HTML 정리 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-09-02-REVIEW-BODY-SANITIZE`
- 원본 기록 시각: 2026-11-30T06:00:00Z

## 작업 분석

시험 후기 본문(HTML)을 서버에서 허용 태그만 남기도록 정리한다. 붙여넣기로 사진이 base64 로 저장되던 구멍(img·video·audio)과 외부 이미지·스크립트·속성을 지우고, 본문 길이를 20000자로 제한한다. 정리 뒤 글자가 없으면 400 POST_BODY_EMPTY.

## 원본 작업 기록

- 2026-11-30T06:00:00Z · [WBS 09.02·09.03 시험 후기 본문 HTML 정리 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/worklogs/WBS-09-02-REVIEW-BODY-SANITIZE__claude-code__20261130T060000Z.md)

## 기록 문서 변경 커밋

- 2026-11-30 17:37 KST · [kkland100](../people/4983bcd26db5.md) · [09.02 : 시험 후기 본문을 허용 태그만 남기도록 서버에서 정리](../commits/BE-c8a195f76ed97fd87be74b7c5e371059ef7ce199.md)
- 2026-12-02 16:28 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #81 from 26-2-CapstoneDesign/feature-09-02-review-body-sanitize](../commits/BE-3d300cc8d9eed28dbced3143e133eede623971d3.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
