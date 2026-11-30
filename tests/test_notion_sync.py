import tempfile
import unittest
from pathlib import Path

from tools.notion_sync import convert_links, sync_notes


class FakeNotion:
    def __init__(self):
        self.created = []
        self.updated = []
        self.trashed = []

    def create_page(self, parent, title, markdown):
        self.created.append((parent, title, markdown))
        return f"page-{len(self.created)}"

    def update_page(self, page_id, markdown):
        self.updated.append((page_id, markdown))

    def trash_page(self, page_id):
        self.trashed.append(page_id)


class NotionSyncTests(unittest.TestCase):
    def test_relative_links_become_github_links(self):
        text = "[member](../people/alice.md) [source](https://example.com)"
        result = convert_links(text, Path("analysis/work/task.md"), "owner/repo", "main")
        self.assertIn("https://github.com/owner/repo/blob/main/analysis/people/alice.md", result)
        self.assertIn("https://example.com", result)

    def test_creates_then_updates_same_page(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            note = root / "analysis" / "people" / "alice.md"
            note.parent.mkdir(parents=True)
            note.write_text("# Alice\n\nFirst version\n")
            mapping = root / ".notion-pages.json"
            client = FakeNotion()
            sync_notes(client, root / "analysis", mapping, "parent", "owner/repo", "main")
            self.assertEqual(len(client.created), 1)
            note.write_text("# Alice\n\nSecond version\n")
            sync_notes(client, root / "analysis", mapping, "parent", "owner/repo", "main")
            self.assertEqual(len(client.created), 1)
            self.assertEqual(len(client.updated), 1)
            self.assertIn("Second version", client.updated[0][1])

    def test_trashes_removed_generated_page_after_replacement_is_created(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            people = root / "analysis" / "people"
            people.mkdir(parents=True)
            old = people / "old.md"
            old.write_text("# Old\n")
            mapping = root / ".notion-pages.json"
            client = FakeNotion()
            sync_notes(client, root / "analysis", mapping, "parent", "owner/repo", "main")
            old.unlink()
            (people / "new.md").write_text("# New\n")

            sync_notes(client, root / "analysis", mapping, "parent", "owner/repo", "main")

            self.assertEqual(client.created[-1][1], "New")
            self.assertEqual(client.trashed, ["page-1"])
            self.assertEqual(set(__import__("json").loads(mapping.read_text())), {"analysis/people/new.md"})


if __name__ == "__main__":
    unittest.main()
