import json
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.summarize_commits import ask_openai, diff_for_commit, summarize_repositories
from tools.generate import commits


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


class SummaryTests(unittest.TestCase):
    def test_openai_summary_checks_evidence_paths(self):
        class Reply:
            def __init__(self, value):
                self.value = value

            def __enter__(self):
                return self

            def __exit__(self, *args):
                pass

            def read(self, *args):
                return self.value

        commit = {"subject": "Add feature", "files": [("A", "feature.py")]}
        response = {"status": "completed", "output": [{"content": [{"type": "output_text", "text": json.dumps({"work": "기능 추가", "contribution": "함수 작성", "evidence_paths": ["feature.py"]})}]}]}
        with patch("tools.summarize_commits.urlopen", return_value=Reply(json.dumps(response).encode())) as mocked:
            result = ask_openai("fake-token", commit, "diff --git a/feature.py", False)
            request = mocked.call_args.args[0]
            self.assertEqual(json.loads(request.data)["model"], "gpt-6-luna")
            self.assertFalse(json.loads(request.data)["store"])
            self.assertEqual(result["evidence_paths"], ["feature.py"])

        response["output"][0]["content"][0]["text"] = json.dumps({"work": "기능 추가", "contribution": "함수 작성", "evidence_paths": ["unseen.py"]})
        with patch("tools.summarize_commits.urlopen", return_value=Reply(json.dumps(response).encode())):
            with self.assertRaisesRegex(RuntimeError, "unverified evidence"):
                ask_openai("fake-token", commit, "diff --git a/feature.py", False)

    def test_summarizes_once_and_excludes_sensitive_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "source"
            repo.mkdir()
            git(repo, "init", "-q")
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.com")
            (repo / "feature.py").write_text("def hello():\n    return 'world'\n")
            (repo / ".env").write_text("API_KEY=supersecretvalue\n")
            git(repo, "add", ".")
            git(repo, "commit", "-qm", "Add feature")
            commit = list(commits(repo))[0]
            diff, partial = diff_for_commit(repo, commit)
            self.assertIn("feature.py", diff)
            self.assertNotIn("supersecretvalue", diff)
            self.assertTrue(partial)

            calls = []
            def fake_analyzer(token, item, source_diff, is_partial):
                calls.append(item["sha"])
                return {"work": "기능 추가", "contribution": "함수 작성", "evidence_paths": ["feature.py"], "partial": is_partial, "model": "test", "prompt_version": 1}

            cache = Path(tmp) / "ai-summaries.json"
            summarize_repositories({"FrontEnd": repo}, cache, "fake-token", analyzer=fake_analyzer)
            summarize_repositories({"FrontEnd": repo}, cache, "fake-token", analyzer=fake_analyzer)
            self.assertEqual(calls, [commit["sha"]])
            self.assertEqual(json.loads(cache.read_text())[f"FrontEnd/{commit['sha']}"]["work"], "기능 추가")


if __name__ == "__main__":
    unittest.main()
