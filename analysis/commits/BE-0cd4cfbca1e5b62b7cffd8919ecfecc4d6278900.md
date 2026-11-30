# 12.07 : 프로필 사진의 촬영 위치(EXIF) 등 메타데이터 제거

- 저장소: [BackEnd](https://github.com/26-2-CapstoneDesign/BackEnd)
- 작성자: [kklannd100](../people/4983bcd26db5.md)
- 작성 시각: 2026-11-29 21:45 KST (`2026-11-29T21:45:16+09:00`)
- 커밋 시각: 2026-11-29 21:45 KST (`2026-11-29T21:45:16+09:00`)
- 커미터: kklannd100
- 원본: [커밋 `0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900`](https://github.com/26-2-CapstoneDesign/BackEnd/commit/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900)

## 변경 파일

- `M` [youth-guide-api/docs/features/WBS-12-07-PROFILE-IMAGE-AGE-BAND.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/docs/features/WBS-12-07-PROFILE-IMAGE-AGE-BAND.md)
- `A` [youth-guide-api/src/main/java/com/youthguide/api/user/domain/ImageMetadataStripper.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/domain/ImageMetadataStripper.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/user/domain/ProfileImageType.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/domain/ProfileImageType.java)
- `M` [youth-guide-api/src/main/java/com/youthguide/api/user/service/ProfileImageService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/service/ProfileImageService.java)
- `A` [youth-guide-api/src/test/java/com/youthguide/api/user/domain/ImageMetadataStripperTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/test/java/com/youthguide/api/user/domain/ImageMetadataStripperTest.java)
- `M` [youth-guide-api/src/test/java/com/youthguide/api/user/service/ProfileImageServiceTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/test/java/com/youthguide/api/user/service/ProfileImageServiceTest.java)

## AI 분석

- 작업: 프로필 사진 업로드·조회 시 JPEG·PNG·WebP의 촬영 위치 등 메타데이터를 제거하는 ImageMetadataStripper 추가 및 ProfileImageService 연동
- 코드상 기여: 제공된 diff 기준으로 ImageMetadataStripper, ProfileImageType.fromContentType, ProfileImageService의 저장·조회 경로 수정과 관련 테스트 일부가 확인됨. 커밋 작성자의 실제 의도나 리뷰 과정은 diff로 확인 불가. diff가 일부만 제공되어 테스트 전체 내용과 나머지 코드는 확인되지 않음
- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/user/domain/ImageMetadataStripper.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/domain/ImageMetadataStripper.java), [youth-guide-api/src/main/java/com/youthguide/api/user/domain/ProfileImageType.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/domain/ProfileImageType.java), [youth-guide-api/src/main/java/com/youthguide/api/user/service/ProfileImageService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/service/ProfileImageService.java), [youth-guide-api/src/test/java/com/youthguide/api/user/domain/ImageMetadataStripperTest.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/test/java/com/youthguide/api/user/domain/ImageMetadataStripperTest.java), [youth-guide-api/docs/features/WBS-12-07-PROFILE-IMAGE-AGE-BAND.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/docs/features/WBS-12-07-PROFILE-IMAGE-AGE-BAND.md)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
