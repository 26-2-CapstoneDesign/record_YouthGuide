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

## 해석

실행 흐름과 변경 이유는 관련 코드·PR·이슈를 확인한 뒤 [작업 문서](../work/README.md)에 기록합니다.
