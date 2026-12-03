# WBS 13.05 마이페이지 1:1 문의 DB·API 계약 설계 작업 기록

- 저장소: BackEnd
- 작업 ID: `WBS-13-05-INQUIRY-CONTRACT`
- 원본 기록 시각: 2026-11-09T20:30:01Z
- 원본 문서의 implementation_status: `NOT_APPLICABLE`
- 원본 문서의 work_status: `IN_REVIEW`
- 원본 문서의 verification_status: `NOT_APPLICABLE`
- 원본 문서의 integration_status: `NOT_MERGED`
- 원본 문서의 deployment_status: `NOT_APPLICABLE`

## 작업 분석

공식 WBS 13.05·13.06 문의 계약 설계안 docs/SPEC-13-05-INQUIRY.md 를 r4 로 개정했다(PROPOSED 유지). closed_at 추가·close_reason 제외, answered 계산 필드, 제목 CR/LF/TAB 금지, 정규화 후 UTF-16 길이, 금칙어·작성 제한 미적용, 답변 1개·2,000자를 확정 사항으로 반영했다. 리터럴 SELECT 평가로 ANSWERED+answer_body NULL 이 CHECK 위반임을 확인했고 고정 문구 대체는 통과함을 확인했다. V14 최종 초안, 13.06 파일 구성, 테스트, 박준현 확인 목록(J1~J11)을 정리했다. 코드·마이그레이션 파일·DB·기존 문서는 바꾸지 않았다.

## 원본 작업 기록

- 2026-11-09T20:30:01Z · [WBS 13.05 마이페이지 1:1 문의 DB·API 계약 설계 작업 기록](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/worklogs/WBS-13-05-INQUIRY-CONTRACT__claude-code__20261109T203001Z.md)

## 기록 문서 변경 커밋

- 2026-11-12 02:37 KST · [kkland100](../people/4983bcd26db5.md) · [docs: 13.05·13.06 문의 기능 설계 및 검증 기록](../commits/BE-76e57a3339d10bd5715a80348863d90d139a9f07.md)
- 2026-11-14 02:48 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #57 from 26-2-CapstoneDesign/feature-13-06-mypage-inquiry](../commits/BE-358ec0abc3319db527afffdb51feeed81077167a.md)

상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.
