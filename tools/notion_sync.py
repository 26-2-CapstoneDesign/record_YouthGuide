"""Mirror reviewed Markdown notes to Notion (Markdown remains the source of truth).

Notion Markdown API: https://developers.notion.com/guides/data-apis/working-with-markdown-content
"""

import argparse
import hashlib
import json
import os
import re
import time
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen


API_ROOT = "https://api.notion.com/v1"
VERSION = "2026-03-11"
LINK = re.compile(r"(?<!!)\[((?:\\.|[^\]])+)\]\(([^)]+\.md)\)")
PARENT_NAV = re.compile(r"^## YouthGuide 자동 기록 목차\s*\n.*?^---\s*$", re.MULTILINE | re.DOTALL)


def convert_links(markdown, path, repository, branch, mapping=None):
    """Replace local Markdown links with Notion pages when synced, else GitHub URLs."""
    mapping = mapping or {}
    def replace(match):
        label, target = match.groups()
        if target.startswith(("https://", "http://")):
            return match.group(0)
        parts = []
        for part in (PurePosixPath(path).parent / target).parts:
            if part == "..":
                if parts:
                    parts.pop()
            elif part != ".":
                parts.append(part)
        absolute = "/".join(parts)
        page = mapping.get(absolute)
        if page:
            return f"[{label}](https://www.notion.so/{page['id'].replace('-', '')})"
        return f"[{label}](https://github.com/{repository}/blob/{quote(branch, safe='')}/{quote(absolute, safe='/')})"

    return LINK.sub(replace, markdown)


class NotionClient:
    def __init__(self, token):
        self.token = token

    def request(self, method, path, data=None):
        body = json.dumps(data, ensure_ascii=False).encode("utf-8") if data is not None else None
        for attempt in range(6):
            request = Request(
                API_ROOT + path,
                data=body,
                method=method,
                headers={
                    "Authorization": f"Bearer {self.token}",
                    "Notion-Version": VERSION,
                    "Content-Type": "application/json",
                },
            )
            try:
                with urlopen(request, timeout=30) as response:
                    return json.load(response)
            except HTTPError as error:
                if error.code in (429, 529) and attempt < 5:
                    delay = int(error.headers.get("Retry-After", "0")) or min(2 ** attempt, 30)
                    time.sleep(delay)
                    continue
                detail = error.read().decode("utf-8", errors="replace")[:500]
                raise RuntimeError(f"Notion API {method} {path}: HTTP {error.code}: {detail}") from error
        raise RuntimeError("Notion API retry limit reached")

    def create_page(self, parent, title, markdown):
        response = self.request("POST", "/pages", {
            "parent": {"page_id": parent},
            "markdown_version": "v2",
            "markdown": markdown,
        })
        return response["id"]

    def update_page(self, page_id, markdown):
        response = self.request("PATCH", f"/pages/{page_id}/markdown", {
            "markdown_version": "v2",
            "type": "replace_content",
            "replace_content": {"new_str": markdown},
        })
        self.check_markdown_response(response)

    def get_markdown(self, page_id):
        response = self.request("GET", f"/pages/{page_id}/markdown?markdown_version=v2")
        if response.get("truncated"):
            raise RuntimeError(f"Notion page {page_id} was truncated; cannot safely update navigation")
        return response["markdown"]

    @staticmethod
    def check_markdown_response(response):
        if response.get("warnings"):
            raise RuntimeError(f"Notion Markdown update warnings: {response['warnings']}")

    def insert_navigation(self, page_id, markdown):
        response = self.request("PATCH", f"/pages/{page_id}/markdown", {
            "markdown_version": "v2",
            "type": "insert_content",
            "insert_content": {"content": markdown, "position": {"type": "start"}},
        })
        self.check_markdown_response(response)

    def update_navigation(self, page_id, old, new):
        response = self.request("PATCH", f"/pages/{page_id}/markdown", {
            "markdown_version": "v2",
            "type": "update_content",
            "update_content": {"content_updates": [{"old_str": old, "new_str": new}]},
        })
        self.check_markdown_response(response)

    def trash_page(self, page_id):
        self.request("PATCH", f"/pages/{page_id}", {"in_trash": True})


def notes_to_sync(analysis):
    for folder in ("people", "timeline", "work", "features"):
        yield from (path for path in sorted((analysis / folder).glob("*.md")) if path.name != "TEMPLATE.md")
    yield from (path for path in sorted((analysis / "pull-requests").glob("*.md")) if path.name != "README.md")
    yield analysis / "pull-requests" / "README.md"
    yield analysis / "README.md"


def sync_notes(client, analysis, mapping_path, parent, repository, branch):
    analysis = Path(analysis)
    mapping_path = Path(mapping_path)
    mapping = json.loads(mapping_path.read_text()) if mapping_path.exists() else {}
    root = analysis.parent
    active_keys = set()
    for path in notes_to_sync(analysis):
        if not path.exists():
            continue
        key = path.relative_to(root).as_posix()
        active_keys.add(key)
        markdown = convert_links(path.read_text(), Path(key), repository, branch, mapping)
        digest = hashlib.sha256(markdown.encode()).hexdigest()
        existing = mapping.get(key)
        if existing and existing["sha256"] == digest:
            continue
        title = next((line[2:].strip() for line in markdown.splitlines() if line.startswith("# ")), path.stem)
        if existing:
            body = re.sub(r"^# [^\n]*\n\s*", "", markdown, count=1)
            client.update_page(existing["id"], body)
            page_id = existing["id"]
        else:
            page_id = client.create_page(parent, title, markdown)
        mapping[key] = {"id": page_id, "sha256": digest}
        mapping_path.parent.mkdir(parents=True, exist_ok=True)
        mapping_path.write_text(json.dumps(mapping, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

    for key in sorted(set(mapping) - active_keys):
        if not key.startswith(f"{analysis.name}/") or not key.endswith(".md"):
            continue
        client.trash_page(mapping[key]["id"])
        del mapping[key]
        mapping_path.write_text(json.dumps(mapping, ensure_ascii=False, indent=2, sort_keys=True) + "\n")

    return mapping


def build_parent_navigation(index_markdown, mapping):
    """Build links to generated Notion pages in the index's category order."""
    lines = ["## YouthGuide 자동 기록 목차", "", "멤버 · 월별 기록 · 작업별 · 기능별 · PR별 순서로 정리한 자동 생성 기록입니다.", ""]
    in_navigation = False
    for line in index_markdown.splitlines():
        if line == "## 멤버":
            in_navigation = True
        if line == "## 분석 기준":
            break
        if not in_navigation:
            continue
        if line.startswith("## "):
            lines.append("#" + line)
        else:
            def notion_link(match):
                label, target = match.groups()
                key = "analysis/" + target
                page = mapping.get(key)
                if not page:
                    raise RuntimeError(f"Missing Notion page mapping for {key}")
                return f"[{label}](https://www.notion.so/{page['id'].replace('-', '')})"

            lines.append(LINK.sub(notion_link, line))
    if not in_navigation:
        raise RuntimeError("Index has no member section")
    lines.extend(["", "---"])
    return "\n".join(lines)


def sync_parent_navigation(client, index_path, mapping, parent):
    desired = build_parent_navigation(Path(index_path).read_text(), mapping)
    current = client.get_markdown(parent)
    match = PARENT_NAV.search(current)
    if match:
        if match.group().strip() != desired.strip():
            client.update_navigation(parent, match.group(), desired)
    else:
        client.insert_navigation(parent, desired)
    verified = client.get_markdown(parent)
    if not PARENT_NAV.search(verified) or "### 멤버" not in verified or "### 기능별" not in verified:
        raise RuntimeError("Notion parent navigation was not visible after sync")
    print("Verified Notion parent navigation: 멤버 → 월별 기록 → 작업별 → 기능별")

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--analysis", type=Path, default=Path("analysis"))
    parser.add_argument("--mapping", type=Path, default=Path("analysis/.notion-pages.json"))
    args = parser.parse_args()
    token = os.environ.get("NOTION_TOKEN")
    parent = os.environ.get("NOTION_PARENT_PAGE_ID")
    repository = os.environ.get("GITHUB_REPOSITORY", "26-2-CapstoneDesign/record_YouthGuide")
    branch = os.environ.get("GITHUB_REF_NAME", "main")
    if not token or not parent:
        raise SystemExit("NOTION_TOKEN and NOTION_PARENT_PAGE_ID are required")
    client = NotionClient(token)
    mapping = sync_notes(client, args.analysis, args.mapping, parent, repository, branch)
    sync_parent_navigation(client, args.analysis / "README.md", mapping, parent)


if __name__ == "__main__":
    main()
