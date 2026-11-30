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
                "work": "서비스 출력 추가",
                "contribution": "새 서비스 파일 작성",
                "evidence_paths": ["service.py"],
                "partial": False,
            }}, ensure_ascii=False))
            generate({"FrontEnd": source}, output)

            commit = output / "commits" / f"FE-{sha}.md"
            self.assertTrue(commit.exists())
            self.assertIn("2026-11-20 10:00 KST", commit.read_text())
            self.assertIn("service.py", commit.read_text())
            self.assertIn("../people/", commit.read_text())
            self.assertIn("## AI 분석", commit.read_text())
            self.assertIn("- 코드상 기여: 새 서비스 파일 작성", commit.read_text())
            people = list((output / "people").glob("*.md"))
            self.assertEqual(len(people), 1)
            self.assertIn(f"../commits/FE-{sha}.md", people[0].read_text())
            self.assertIn("AI 작업: 서비스 출력 추가", people[0].read_text())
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


if __name__ == "__main__":
    unittest.main()
