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

**왜**: 사진은 비회원에게도 공개되므로 촬영 위치(GPS) 등 메타데이터 노출을 막기 위함. 문서 D8에 동기가 명시됨.

**무엇을**: ImageMetadataStripper 신규 추가: JPEG APP1·APP13·COM, PNG eXIf/tEXt 등, WebP EXIF·XMP를 제거하고 JPEG 방향만 최소 Exif로 보존. ProfileImageService는 저장 시(upload)와 내보내기 시(get) 모두 strip을 적용하며 깨진 파일은 400/404로 처리.

**어떻게**: strip 결과를 저장하고 get에서 재적용해 기존 사진도 정리. 픽셀은 재인코딩하지 않고 세그먼트 단위로 복사. 변경 파일 중 diff 일부만 제공되어 ProfileImageService의 나머지 부분과 테스트 본문은 확인 범위 밖이며, 테스트 실행 결과는 확인되지 않음.

- 근거 파일: [youth-guide-api/src/main/java/com/youthguide/api/user/domain/ImageMetadataStripper.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/domain/ImageMetadataStripper.java), [youth-guide-api/src/main/java/com/youthguide/api/user/domain/ProfileImageType.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/domain/ProfileImageType.java), [youth-guide-api/src/main/java/com/youthguide/api/user/service/ProfileImageService.java](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/src/main/java/com/youthguide/api/user/service/ProfileImageService.java), [youth-guide-api/docs/features/WBS-12-07-PROFILE-IMAGE-AGE-BAND.md](https://github.com/26-2-CapstoneDesign/BackEnd/blob/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900/youth-guide-api/docs/features/WBS-12-07-PROFILE-IMAGE-AGE-BAND.md)
- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff

AI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.
