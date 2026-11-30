import tempfile
import unittest
from pathlib import Path

from tools.notion_sync import build_parent_navigation, convert_links, sync_notes, sync_parent_navigation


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
    def test_parent_navigation_uses_notion_links_and_category_order(self):
        index = "# Index\n\n## 멤버\n\n- [Alice](people/alice.md)\n\n## 월별 기록\n\n- [2026-09](timeline/2026-09.md)\n\n## 작업별\n\n- [작업](work/README.md)\n\n## 기능별\n\n- [기능](features/README.md)\n\n## 분석 기준\n"
        mapping = {
            "analysis/people/alice.md": {"id": "1111-2222"},
            "analysis/timeline/2026-09.md": {"id": "3333-4444"},
            "analysis/work/README.md": {"id": "5555-6666"},
            "analysis/features/README.md": {"id": "7777-8888"},
        }
        nav = build_parent_navigation(index, mapping)
        self.assertLess(nav.index("### 멤버"), nav.index("### 월별 기록"))
        self.assertLess(nav.index("### 월별 기록"), nav.index("### 작업별"))
        self.assertLess(nav.index("### 작업별"), nav.index("### 기능별"))
        self.assertIn("https://www.notion.so/11112222", nav)

    def test_parent_navigation_preserves_other_content_and_updates_in_place(self):
        class Parent:
            markdown = "Existing parent content\n"
            inserts = 0
            updates = 0

            def get_markdown(self, page_id):
                return self.markdown

            def insert_navigation(self, page_id, nav):
                self.inserts += 1
                self.markdown = nav + "\n\n" + self.markdown

            def update_navigation(self, page_id, old, new):
                self.updates += 1
                self.markdown = self.markdown.replace(old, new, 1)

        with tempfile.TemporaryDirectory() as tmp:
            index = Path(tmp) / "README.md"
            index.write_text("## 멤버\n\n- [Alice](people/alice.md)\n\n## 기능별\n\n- [기능](features/README.md)\n\n## 분석 기준\n")
            mapping = {"analysis/people/alice.md": {"id": "1111"}, "analysis/features/README.md": {"id": "2222"}}
            parent = Parent()
            sync_parent_navigation(parent, index, mapping, "parent")
            sync_parent_navigation(parent, index, mapping, "parent")
            self.assertEqual((parent.inserts, parent.updates), (1, 0))
            index.write_text(index.read_text().replace("Alice", "Alicia"))
            sync_parent_navigation(parent, index, mapping, "parent")
            self.assertEqual((parent.inserts, parent.updates), (1, 1))
            self.assertIn("Existing parent content", parent.markdown)
            self.assertIn("Alicia", parent.markdown)

    def test_relative_links_become_github_links(self):
        text = "[member](../people/alice.md) [source](https://example.com)"
        result = convert_links(text, Path("analysis/work/task.md"), "owner/repo", "main")
        self.assertIn("https://github.com/owner/repo/blob/main/analysis/people/alice.md", result)
        self.assertIn("https://example.com", result)

    def test_escaped_bracket_in_pr_title_keeps_link_convertible(self):
        text = r"- [#36 \[WIP\] 프로필 아이콘 작업](FE-36.md)"
        mapping = {"analysis/pull-requests/FE-36.md": {"id": "1234-5678"}}
        result = convert_links(text, Path("analysis/pull-requests/README.md"), "owner/repo", "main", mapping)
        self.assertIn("https://www.notion.so/12345678", result)
        self.assertNotIn("FE-36.md", result)

    def test_pr_index_links_to_synced_notion_pr_pages(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            pr_dir = root / "analysis" / "pull-requests"
            pr_dir.mkdir(parents=True)
            (pr_dir / "FE-7.md").write_text("# PR 7\n\n## 왜\n\n이유\n")
            (pr_dir / "README.md").write_text("# PR별\n\n- [PR 7](FE-7.md)\n")
            client = FakeNotion()
            sync_notes(client, root / "analysis", root / "mapping.json", "parent", "owner/repo", "main")
            self.assertEqual(client.created[0][1], "PR 7")
            self.assertEqual(client.created[1][1], "PR별")
            self.assertIn("https://www.notion.so/page1", client.created[1][2])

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
