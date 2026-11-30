import subprocess
import tempfile
import unittest
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

from tools.generate import AUTHOR_IDENTITIES, generate, kst, parse_date, person_id


def git(repo, *args, env=None):
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
        env=env,
    ).stdout.strip()


class GenerateTests(unittest.TestCase):
    def test_dates_with_different_offsets_sort_by_actual_time(self):
        self.assertLess(parse_date("2026-11-20T09:00:00+09:00"), parse_date("2026-11-20T01:00:00Z"))

    def test_same_author_with_two_commit_emails_has_one_person_note(self):
        self.assertEqual(person_id("eoyan", "first@example.com"), person_id("eoyan", "second@example.com"))

    def test_verified_github_aliases_share_person_note(self):
        for first, second in (
            (("hyewon", "f881a6b1d13ee1ec"), ("kklannd100", "f881a6b1d13ee1ec")),
            (("ta4oozlp719", "996c224fd139f613"), ("김혜린", "e9e7d0567ec44370")),
            (("kimjungbin", "9e30ceabdd4f5829"), ("qwerpoiu1020", "9e30ceabdd4f5829")),
        ):
            with self.subTest(first=first, second=second):
                self.assertEqual(AUTHOR_IDENTITIES[first][0], AUTHOR_IDENTITIES[second][0])

    def test_alias_mapping_only_applies_to_verified_email(self):
        fingerprint = hashlib.sha256(b"known@example.com").hexdigest()[:16]
        with patch.dict(AUTHOR_IDENTITIES, {("new-alias", fingerprint): ("known-account", "Known")}):
            self.assertNotEqual(person_id("new-alias", "known@example.com"), person_id("new-alias", "other@example.com"))

    def test_utc_z_timestamp_is_converted_to_kst(self):
        self.assertEqual(kst("2026-10-08T19:39:14Z"), "2026-10-09 04:39 KST")

    def test_generates_linked_commit_person_and_timeline_notes_idempotently(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            source.mkdir()
            git(source, "init", "-q")
            git(source, "config", "user.name", "Test Author")
            git(source, "config", "user.email", "test@example.com")
            (source / "service.py").write_text("print('hello')\n")
            git(source, "add", ".")
            git(source, "commit", "-qm", "Add service", env={
                **__import__("os").environ,
                "GIT_AUTHOR_DATE": "2026-11-20T10:00:00+09:00",
                "GIT_COMMITTER_DATE": "2026-11-20T10:05:00+09:00",
            })
            sha = git(source, "rev-parse", "HEAD")
            output = root / "analysis"
            output.mkdir()
            (output / "ai-summaries.json").write_text(json.dumps({f"FrontEnd/{sha}": {
                "why": "출력 서비스가 필요함",
                "what": "서비스 출력 추가",
                "how": "새 서비스 파일 작성",
                "evidence_paths": ["service.py"],
                "partial": False,
            }}, ensure_ascii=False))
            generate({"FrontEnd": source}, output)

            commit = output / "commits" / f"FE-{sha}.md"
            self.assertTrue(commit.exists())
            self.assertIn("2026-11-20 10:00 KST", commit.read_text())
            self.assertIn("service.py", commit.read_text())
            self.assertIn("../people/", commit.read_text())
            self.assertIn("## 왜", commit.read_text())
            self.assertIn("## 무엇을", commit.read_text())
            self.assertIn("## 어떻게", commit.read_text())
            self.assertIn("새 서비스 파일 작성", commit.read_text())
            people = list((output / "people").glob("*.md"))
            self.assertEqual(len(people), 1)
            self.assertIn(f"../commits/FE-{sha}.md", people[0].read_text())
            self.assertIn("무엇을: 서비스 출력 추가", people[0].read_text())
            self.assertIn(f"../commits/FE-{sha}.md", (output / "timeline" / "2026-11.md").read_text())

            first = {p.relative_to(output): p.read_bytes() for p in output.rglob("*.md")}
            generate({"FrontEnd": source}, output)
            second = {p.relative_to(output): p.read_bytes() for p in output.rglob("*.md")}
            self.assertEqual(first, second)

    def test_navigation_and_commit_lists_are_ascending(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            source.mkdir()
            git(source, "init", "-q")
            git(source, "config", "user.name", "Committer")
            git(source, "config", "user.email", "committer@example.com")
            for day, author in (("2026-09-10", "Zoe"), ("2026-10-10", "Alice"), ("2026-11-10", "Alice")):
                (source / f"{day}.txt").write_text(day)
                git(source, "add", ".")
                git(source, "commit", "-qm", day, env={
                    **__import__("os").environ,
                    "GIT_AUTHOR_NAME": author,
                    "GIT_AUTHOR_EMAIL": f"{author.lower()}@example.com",
                    "GIT_AUTHOR_DATE": f"{day}T10:00:00+09:00",
                    "GIT_COMMITTER_DATE": f"{day}T10:05:00+09:00",
                })
            output = root / "analysis"
            work = output / "work"
            work.mkdir(parents=True)
            (work / "a.md").write_text("# Zeta work\n")
            (work / "z.md").write_text("# Alpha work\n")
            generate({"FrontEnd": source}, output)

            index = (output / "README.md").read_text()
            self.assertLess(index.index("## 멤버"), index.index("## 월별"))
            self.assertLess(index.index("## 월별"), index.index("## 작업별"))
            self.assertLess(index.index("## 작업별"), index.index("## 기능별"))
            self.assertLess(index.index("[Alice]"), index.index("[Zoe]"))
            self.assertLess(index.index("[2026-09]"), index.index("[2026-10]"))
            self.assertLess(index.index("[2026-10]"), index.index("[2026-11]"))
            self.assertLess(index.index("[Alpha work]"), index.index("[Zeta work]"))
            alice = (output / "people" / f"{person_id('Alice', 'alice@example.com')}.md").read_text()
            self.assertLess(alice.index("2026-10-10"), alice.index("2026-11-10"))

    def test_source_worklogs_and_features_become_linked_analysis_notes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "frontend"
            worklogs = source / "ai_team_docs" / "docs" / "worklogs"
            features = source / "ai_team_docs" / "docs" / "features"
            worklogs.mkdir(parents=True)
            features.mkdir(parents=True)
            git(source, "init", "-q")
            git(source, "config", "user.name", "Alice")
            git(source, "config", "user.email", "alice@example.com")
            (worklogs / "login-ui__alice.md").write_text("# 로그인 화면 작업\n\n```yaml\nrecord_type: session\ntemplate: false\ntask_id: login-ui\nfeature_id: LOGIN\nsummary_ko: 로그인 버튼과 입력 검사를 구현했다.\nrecorded_at: '2026-11-01T00:00:00Z'\nimplementation_status: IMPLEMENTED\n```\n")
            (features / "LOGIN.md").write_text("# 로그인\n\n```yaml\nrecord_type: feature\ntemplate: false\nfeature_id: LOGIN\nsummary_ko: 로그인 화면과 API를 연결한다.\nupdated_at: '2026-11-02T00:00:00Z'\nintegration_status: NOT_MERGED\nconnections:\n  - from: {path: Login.jsx, symbol: submit}\n    to: {path: authClient.js, symbol: login}\n```\n")
            git(source, "add", ".")
            git(source, "commit", "-qm", "Document login work")
            output = root / "analysis"
            generate({"FrontEnd": source}, output)

            work = output / "work" / "AUTO-FE-login-ui.md"
            feature = output / "features" / "AUTO-LOGIN.md"
            self.assertIn("로그인 버튼과 입력 검사를 구현했다.", work.read_text())
            self.assertIn("../features/AUTO-LOGIN.md", work.read_text())
            self.assertIn("../work/AUTO-FE-login-ui.md", feature.read_text())
            self.assertIn("Login.jsx → authClient.js", feature.read_text())
            self.assertIn("원본 작업 기록", work.read_text())
            self.assertIn("기록 문서 변경 커밋", work.read_text())
            index = (output / "README.md").read_text()
            self.assertIn("work/AUTO-FE-login-ui.md", index)
            self.assertIn("features/AUTO-LOGIN.md", index)

            manual = output / "work" / "manual.md"
            manual.write_text("# 수동 분석\n")
            (worklogs / "login-ui__alice.md").unlink()
            generate({"FrontEnd": source}, output)
            self.assertFalse(work.exists())
            self.assertTrue(manual.exists())

    def test_pr_summary_links_to_commit_person_and_notion_index(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "source"
            source.mkdir()
            git(source, "init", "-q")
            git(source, "config", "user.name", "alice")
            git(source, "config", "user.email", "alice@example.com")
            (source / "login.py").write_text("def login(): pass\n")
            git(source, "add", ".")
            git(source, "commit", "-qm", "Add login")
            sha = git(source, "rev-parse", "HEAD")
            output = root / "analysis"
            output.mkdir()
            (output / "pr-index.json").write_text(json.dumps({"FrontEnd/7": {
                "repo": "FrontEnd", "number": 7, "title": "Login", "author": "alice",
                "created_at": "2026-11-20T00:00:00Z", "merged_at": "2026-11-21T00:00:00Z",
                "base": "develop", "head_sha": sha, "url": "https://github.com/example/pull/7", "commits": [sha],
            }}))
            (output / "ai-pr-summaries.json").write_text(json.dumps({"FrontEnd/7": {
                "why": "Login needed", "what": "Added login", "how": "Added login.py",
                "evidence_paths": ["login.py"], "partial": False,
            }}))
            generate({"FrontEnd": source}, output)
            pr_note = (output / "pull-requests" / "FE-7.md").read_text()
            self.assertIn("## 왜\n\nLogin needed", pr_note)
            self.assertIn("## 무엇을\n\nAdded login", pr_note)
            self.assertIn("## 어떻게\n\nAdded login.py", pr_note)
            self.assertIn(f"../commits/FE-{sha}.md", pr_note)
            self.assertIn("pull-requests/README.md", (output / "README.md").read_text())
            self.assertIn("../pull-requests/FE-7.md", (output / "people" / f"{person_id('alice', 'alice@example.com')}.md").read_text())


if __name__ == "__main__":
    unittest.main()
