import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.summarize_prs import collect_prs, pr_diff


class PullRequestSummaryTests(unittest.TestCase):
    def test_pr_diff_excludes_sensitive_files_and_truncates(self):
        diff, partial = pr_diff([
            {"filename": ".env", "status": "modified", "patch": "+API_KEY=secretvalue"},
            {"filename": "app.py", "status": "modified", "patch": "+TOKEN=secretvalue\n+print('hello')"},
        ])
        self.assertTrue(partial)
        self.assertNotIn("secretvalue", diff)
        self.assertIn("print('hello')", diff)

    def test_existing_pr_is_reanalyzed_when_prompt_changes(self):
        pr = {"number": 7, "title": "Add login", "body": "Need login", "user": {"login": "alice"}, "created_at": "2026-11-20T00:00:00Z", "updated_at": "2026-11-20T01:00:00Z", "merged_at": None, "closed_at": None, "base": {"ref": "develop"}, "head": {"sha": "abc"}, "html_url": "https://github.com/example/pull/7"}
        files = [{"filename": "login.py", "status": "added", "patch": "+def login(): pass"}]
        with tempfile.TemporaryDirectory() as tmp:
            index = Path(tmp) / "index.json"
            cache = Path(tmp) / "cache.json"
            cache.write_text(json.dumps({"FrontEnd/7": {"work": "old", "prompt_version": 1}}))
            def fake_paged(token, path):
                if path.endswith("?state=all"):
                    return [pr] if "FrontEnd" in path else []
                if path.endswith("/files"):
                    return files
                return [{"sha": "abc"}]
            result = {"why": "Need login", "what": "Added login", "how": "login.py", "evidence_paths": ["login.py"], "prompt_version": 2}
            with patch("tools.summarize_prs.paged", side_effect=fake_paged), patch("tools.summarize_prs.ask_with_fallback", return_value=result) as analyzer:
                collect_prs("source-token", index, cache, "claude", None, limit=None)
                self.assertEqual(analyzer.call_count, 1)
                collect_prs("source-token", index, cache, "claude", None, limit=None)
                self.assertEqual(analyzer.call_count, 1)
            self.assertEqual(json.loads(index.read_text())["FrontEnd/7"]["commits"], ["abc"])
            self.assertEqual(json.loads(cache.read_text())["FrontEnd/7"]["why"], "Need login")


if __name__ == "__main__":
    unittest.main()
