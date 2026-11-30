# Git 작성자 이름 연결 근거

Git 커밋의 `author.name`은 저장소나 기기 설정에 따라 달라질 수 있습니다. 팀원 페이지는 아래 GitHub 계정 연결이 확인된 작성자 이름만 합칩니다. 개별 커밋 페이지에는 원래 Git 작성자 이름을 그대로 남깁니다.

| 팀원 페이지 | Git 작성자 이름 | GitHub 계정 연결 근거 |
| --- | --- | --- |
| `kkland100` | `hyewon`, `kklannd100` | [hyewon 커밋](https://github.com/26-2-CapstoneDesign/BackEnd/commit/358ec0abc3319db527afffdb51feeed81077167a), [kklannd100 커밋](https://github.com/26-2-CapstoneDesign/BackEnd/commit/0cd4cfbca1e5b62b7cffd8919ecfecc4d6278900) 모두 GitHub 작성자 `kkland100` |
| `김혜린` | `ta4oozlp719`, `김혜린` | [ta4oozlp719 커밋](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/72c4e0777916f923dfa85756de1885851f690736), [김혜린 커밋](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/7fd38e2ab7c056ed6dffa0f2943d8f5398f38870) 모두 GitHub 작성자 `hyelin93` |
| `KimJungbin` | `KimJungbin`, `qwerpoiu1020` | [KimJungbin 커밋](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/2316532bfff5a797f697c0a16ff4eb56aa3999a4), [qwerpoiu1020 커밋](https://github.com/26-2-CapstoneDesign/FrontEnd/commit/70afbb4b5cdbd1dcfd90994bf0536a5afce5fa97) 모두 GitHub 작성자 `qwerpoiu1020` |

새 이름이 나타나면 GitHub 커밋의 계정 연결이나 팀원의 확인을 근거로 `tools/generate.py`의 `AUTHOR_IDENTITIES`에 추가합니다. 이름이 비슷하다는 이유만으로 합치지 않습니다.
