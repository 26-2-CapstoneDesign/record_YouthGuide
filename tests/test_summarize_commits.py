import json
from io import BytesIO
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import HTTPError

from tools.summarize_commits import PROMPT_VERSION, ask_claude, ask_openai, ask_with_fallback, diff_for_commit, summarize_repositories
from tools.generate import commits


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], check=True, capture_output=True, text=True).stdout.strip()


class SummaryTests(unittest.TestCase):
    def test_openai_is_used_only_when_claude_fails(self):
        commit = {"subject": "Add feature", "files": [("A", "feature.py")]}
        openai_result = {"why": "이유", "what": "작업", "how": "방법", "evidence_paths": [], "model": "gpt-6-luna"}
        with patch("tools.summarize_commits.ask_claude", side_effect=RuntimeError("Claude API HTTP 503")) as claude:
            with patch("tools.summarize_commits.ask_openai", return_value=openai_result) as openai:
                self.assertEqual(ask_with_fallback("claude-key", "openai-key", commit, "diff", False), openai_result)
                claude.assert_called_once()
                openai.assert_called_once_with("openai-key", commit, "diff", False)
        with patch("tools.summarize_commits.ask_claude", return_value={"model": "claude-haiku-5-5"}):
            with patch("tools.summarize_commits.ask_openai") as openai:
                self.assertEqual(ask_with_fallback("claude-key", "openai-key", commit, "diff", False)["model"], "claude-haiku-5-5")
                openai.assert_not_called()

    def test_claude_summary_uses_linked_api_key_and_checks_evidence(self):
        class Reply:
            def __enter__(self):
                return self

            def __exit__(self, *args):
                pass

            def read(self):
                return json.dumps({"stop_reason": "end_turn", "content": [{"type": "text", "text": json.dumps({"why": "요구사항", "what": "기능 추가", "how": "함수 작성", "evidence_paths": ["feature.py"]})}]}).encode()

        commit = {"subject": "Add feature", "files": [("A", "feature.py")]}
        with patch("tools.summarize_commits.urlopen", return_value=Reply()) as mocked:
            result = ask_claude("fake-key", commit, "diff", False)
        request = mocked.call_args.args[0]
        payload = json.loads(request.data)
        self.assertEqual(request.full_url, "https://api.anthropic.com/v1/messages")
        self.assertEqual(request.get_header("Authorization"), "Bearer fake-key")
        self.assertEqual(request.get_header("Anthropic-version"), "2026-10-21")
        self.assertEqual(payload["model"], "claude-haiku-5-5")
        self.assertEqual(payload["thinking"], {"type": "disabled"})
        self.assertEqual(payload["max_tokens"], 1024)
        self.assertEqual(payload["output_config"]["format"]["type"], "json_schema")
        self.assertEqual(result["model"], "claude-haiku-5-5")
        self.assertEqual(result["evidence_paths"], ["feature.py"])

    def test_claude_billing_error_is_not_retried(self):
        detail = json.dumps({"error": {"type": "billing_error", "message": "No credits"}}).encode()
        error = HTTPError("https://api.anthropic.com/v1/messages", 402, "Payment Required", {}, BytesIO(detail))
        commit = {"subject": "Add feature", "files": [("A", "feature.py")]}
        with patch("tools.summarize_commits.urlopen", side_effect=error) as mocked:
            with patch("tools.summarize_commits.time.sleep") as sleep:
                with self.assertRaisesRegex(RuntimeError, "Claude API billing"):
                    ask_claude("fake-key", commit, "diff", False)
                self.assertEqual(mocked.call_count, 1)
                sleep.assert_not_called()

    def test_exhausted_credits_are_not_retried(self):
        detail = json.dumps({"error": {"code": "credit_balance_exhausted"}}).encode()
        error = HTTPError("https://api.openai.com/v1/responses", 429, "Too Many Requests", {}, BytesIO(detail))
        commit = {"subject": "Add feature", "files": [("A", "feature.py")]}
        with patch("tools.summarize_commits.urlopen", side_effect=error) as mocked:
            with patch("tools.summarize_commits.time.sleep") as sleep:
                with self.assertRaisesRegex(RuntimeError, "credit balance exhausted"):
                    ask_openai("fake-token", commit, "diff", False)
                self.assertEqual(mocked.call_count, 1)
                sleep.assert_not_called()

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
        response = {"status": "completed", "output": [{"content": [{"type": "output_text", "text": json.dumps({"why": "요구사항", "what": "기능 추가", "how": "함수 작성", "evidence_paths": ["feature.py"]})}]}]}
        with patch("tools.summarize_commits.urlopen", return_value=Reply(json.dumps(response).encode())) as mocked:
            result = ask_openai("fake-token", commit, "diff --git a/feature.py", False)
            request = mocked.call_args.args[0]
            self.assertEqual(json.loads(request.data)["model"], "gpt-6-luna")
            self.assertFalse(json.loads(request.data)["store"])
            self.assertEqual(result["evidence_paths"], ["feature.py"])

        response["output"][0]["content"][0]["text"] = json.dumps({"why": "요구사항", "what": "기능 추가", "how": "함수 작성", "evidence_paths": ["unseen.py"]})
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
                return {"why": "근거 부족", "what": "기능 추가", "how": "함수 작성", "evidence_paths": ["feature.py"], "partial": is_partial, "model": "test", "prompt_version": PROMPT_VERSION}

            cache = Path(tmp) / "ai-summaries.json"
            summarize_repositories({"FrontEnd": repo}, cache, "fake-token", analyzer=fake_analyzer)
            summarize_repositories({"FrontEnd": repo}, cache, "fake-token", analyzer=fake_analyzer)
            self.assertEqual(calls, [commit["sha"]])
            self.assertEqual(json.loads(cache.read_text())[f"FrontEnd/{commit['sha']}"]["what"], "기능 추가")

    def test_unlimited_backfill_summarizes_all_pending_commits(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "source"
            repo.mkdir()
            git(repo, "init", "-q")
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.com")
            for index in range(2):
                (repo / f"feature{index}.py").write_text(f"print({index})\n")
                git(repo, "add", ".")
                git(repo, "commit", "-qm", f"Add feature {index}")
            calls = []

            def fake_analyzer(token, commit, diff, partial):
                calls.append(commit["sha"])
                return {"why": "근거 부족", "what": "추가", "how": "작성", "evidence_paths": [], "partial": partial, "model": "test", "prompt_version": PROMPT_VERSION}

            cache = Path(tmp) / "ai-summaries.json"
            summarize_repositories({"FrontEnd": repo}, cache, "fake-token", limit=None, analyzer=fake_analyzer)
            self.assertEqual(len(calls), 2)
            self.assertEqual(len(json.loads(cache.read_text())), 2)

    def test_commit_with_only_sensitive_files_gets_explicit_evidence_limit(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = Path(tmp) / "source"
            repo.mkdir()
            git(repo, "init", "-q")
            git(repo, "config", "user.name", "Test")
            git(repo, "config", "user.email", "test@example.com")
            (repo / ".env").write_text("SECRET=hiddenvalue\n")
            git(repo, "add", ".")
            git(repo, "commit", "-qm", "Update env")
            sha = git(repo, "rev-parse", "HEAD")
            cache = Path(tmp) / "cache.json"
            with patch("tools.summarize_commits.ask_openai") as analyzer:
                summarize_repositories({"FrontEnd": repo}, cache, "unused", limit=None, analyzer=analyzer)
                analyzer.assert_not_called()
            result = json.loads(cache.read_text())[f"FrontEnd/{sha}"]
            self.assertEqual(result["model"], "evidence-rule")
            self.assertIn("확인할 수 없음", result["how"])


if __name__ == "__main__":
    unittest.main()
