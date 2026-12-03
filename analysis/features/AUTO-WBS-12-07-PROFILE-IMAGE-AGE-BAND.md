# 프로필 사진·시험 후기 연령대 표시 API (WBS 12.07 일부)

- 기능 ID: `WBS-12-07-PROFILE-IMAGE-AGE-BAND`

## 저장소별 기능 분석

### BackEnd

마이페이지 프로필 사진(올리기·조회·지우기)과 시험 후기 연령대 표시 켜기·끄기 API를 추가했다. 사진은 DB 테이블(member_profile_image, MEDIUMBLOB, 2MB 이하, JPEG·PNG·WebP)에 저장하고 형식은 파일 시그니처로만 판별한다. 연령대는 후기를 쓸 때 생년월일로 만 나이를 계산해 항상 저장하고, 화면에는 작성자의 지금 공개 설정이 켜져 있을 때만 보인다(끄면 모두 숨김, 다시 켜면 다시 보임). V20 마이그레이션을 추가했다.

- 원본 문서의 implementation_status: `IMPLEMENTED`
- 원본 문서의 verification_status: `PARTIAL`
- 원본 문서의 integration_status: `BRANCH_ONLY`
- 원본 문서의 deployment_status: `NOT_DEPLOYED`
- [원본 기능 문서](https://github.com/26-2-CapstoneDesign/BackEnd/blob/d9ba8dfff9ae365f9d25dd8561c76364cccde3e7/youth-guide-api/docs/features/WBS-12-07-PROFILE-IMAGE-AGE-BAND.md)

## 관련 작업

- [WBS-12-07-PROFILE-IMAGE-AGE-BAND](../work/AUTO-BE-WBS-12-07-PROFILE-IMAGE-AGE-BAND.md)

## 기록 문서 변경 커밋

- 2026-11-25 03:46 KST · [kkland100](../people/4983bcd26db5.md) · [12.07 : 프로필 사진·연령대 표시 기능 기록·작업 로그·상태 갱신](../commits/BE-c43192e2b1c780c0fbf29efa2341d8496e45df5f.md)
- 2026-11-27 04:34 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #76 from 26-2-CapstoneDesign/feature-12-07-profile-image-age-band](../commits/BE-a42405d942c003b78e516bf9db2fe6800e6ec673.md)
- 2026-11-29 21:28 KST · [kkland100](../people/4983bcd26db5.md) · [12.07 : 시험 후기 연령대는 서로 공개한 회원끼리만 보이도록 수정](../commits/BE-d9f2f85fcd301727d6b266838f8b14b41237fd0e.md)
- 2026-11-29 21:45 KST · [kkland100](../people/4983bcd26db5.md) · [12.07 : 프로필 사진의 촬영 위치(EXIF) 등 메타데이터 제거](../commits/BE-0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900.md)
- 2026-11-30 01:37 KST · [eoyan](../people/246b1d12d2ef.md) · [Merge pull request #79 from 26-2-CapstoneDesign/feature-12-07-profile-image-exif](../commits/BE-e36dda96b198ed8dc1c08bc09ebd05d2708a150c.md)
- 2026-12-02 01:07 KST · [kkland100](../people/4983bcd26db5.md) · [Merge remote-tracking branch 'origin/develop' into feature-12-07-age-band-viewer-rule](../commits/BE-88c002f7671b0500e166eb99fe909e6c5400f666.md)
- 2026-12-04 01:48 KST · [kkland100](../people/4983bcd26db5.md) · [Merge pull request #78 from 26-2-CapstoneDesign/feature-12-07-age-band-viewer-rule](../commits/BE-7ae11fa3464971b74e2e068fac683cbb4c549193.md)

기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.
