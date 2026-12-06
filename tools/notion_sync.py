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
CATEGORIES = (("people", "멤버별", "멤버"), ("timeline", "월별 기록", "월별 기록"), ("work", "작업별", "작업별"), ("features", "기능별", "기능별"), ("pull-requests", "PR별", "PR별"))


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

    def move_page(self, page_id, parent):
        self.request("POST", f"/pages/{page_id}/move", {"parent": {"type": "page_id", "page_id": parent}})

    def get_page_parent(self, page_id):
        parent = self.request("GET", f"/pages/{page_id}")["parent"]
        return parent.get("page_id") or parent.get("database_id")


def notes_to_sync(analysis):
    for folder in ("people", "timeline", "work", "features"):
        yield from (path for path in sorted((analysis / folder).glob("*.md")) if path.name != "TEMPLATE.md")
    yield from (path for path in sorted((analysis / "pull-requests").glob("*.md")) if path.name != "README.md")
    yield analysis / "pull-requests" / "README.md"


def save_mapping(path, mapping):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(mapping, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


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
        mapping[key] = {**(existing or {}), "id": page_id, "sha256": digest}
        if not existing:
            mapping[key]["parent"] = parent
        save_mapping(mapping_path, mapping)

    for key in sorted(set(mapping) - active_keys):
        if key == f"{analysis.name}/README.md" or not key.startswith(f"{analysis.name}/") or not key.endswith(".md"):
            continue
        client.trash_page(mapping[key]["id"])
        del mapping[key]
        save_mapping(mapping_path, mapping)

    return mapping


def category_markdown(index, folder, title, heading):
    section = re.search(rf"(?ms)^## {re.escape(heading)}\s*\n(.*?)(?=^## |\Z)", index)
    if not section:
        raise RuntimeError(f"Index has no {heading} section")
    lines = [line for line in section.group(1).strip().splitlines()
             if f"]({folder}/README.md)" not in line]
    return f"## YouthGuide {title} 목차\n\n" + "\n".join(lines).strip() + "\n\n---"


def organize_pages(client, analysis, mapping_path, parent, repository, branch):
    """Keep one generated archive under the parent, with category pages holding the notes."""
    analysis = Path(analysis)
    mapping_path = Path(mapping_path)
    mapping = json.loads(mapping_path.read_text()) if mapping_path.exists() else {}
    index = (analysis / "README.md").read_text()
    root_key = f"{analysis.name}/README.md"
    root = mapping.get(root_key)
    if not root:
        page_id = client.create_page(parent, "YouthGuide 작업 기록", "# YouthGuide 작업 기록\n\n자동 기록은 분류별 페이지에서 확인하세요.\n")
        root = mapping[root_key] = {"id": page_id, "parent": parent, "compact": True}
        save_mapping(mapping_path, mapping)
    elif not root.get("compact"):
        # Do this before adding children: Notion refuses replace_content if it would delete them.
        client.update_page(root["id"], "자동 기록은 분류별 페이지에서 확인하세요.\n")
        root["compact"] = True
        root["parent"] = parent
        save_mapping(mapping_path, mapping)

    for folder, title, _ in CATEGORIES:
        key = f"notion:{folder}"
        page = mapping.get(key)
        if not page:
            page_id = client.create_page(root["id"], title, f"# {title}\n")
            mapping[key] = {"id": page_id, "parent": root["id"]}
            save_mapping(mapping_path, mapping)

    for folder, _, _ in CATEGORIES:
        destination = mapping[f"notion:{folder}"]["id"]
        for key in sorted(mapping):
            if not key.startswith(f"{analysis.name}/{folder}/") or not key.endswith(".md"):
                continue
            page = mapping[key]
            if page.get("parent") != destination:
                current_parent = client.get_page_parent(page["id"])
                if not current_parent or current_parent.replace("-", "").lower() != destination.replace("-", "").lower():
                    client.move_page(page["id"], destination)
                page["parent"] = destination
                save_mapping(mapping_path, mapping)

    for folder, title, heading in CATEGORIES:
        page = mapping[f"notion:{folder}"]
        if folder == "pull-requests":
            source = (analysis / folder / "README.md").read_text()
            navigation = f"## YouthGuide {title} 목차\n\n" + re.sub(r"^# [^\n]*\n\s*", "", source, count=1).strip() + "\n\n---"
            source_path = Path(f"{analysis.name}/{folder}/README.md")
        else:
            navigation = category_markdown(index, folder, title, heading)
            source_path = Path(root_key)
        navigation = convert_links(navigation, source_path, repository, branch, mapping)
        digest = hashlib.sha256(navigation.encode()).hexdigest()
        if page.get("navigation_sha256") == digest:
            continue
        current = client.get_markdown(page["id"])
        pattern = re.compile(rf"^## YouthGuide {re.escape(title)} 목차\s*\n.*?^---\s*$", re.MULTILINE | re.DOTALL)
        match = pattern.search(current)
        if match:
            client.update_navigation(page["id"], match.group(), navigation)
        else:
            client.insert_navigation(page["id"], navigation)
        page["navigation_sha256"] = digest
        save_mapping(mapping_path, mapping)

    return mapping


def build_parent_navigation(index_markdown, mapping):
    """Show only category entry points on the parent page."""
    lines = ["## YouthGuide 자동 기록 목차", "", "멤버 · 월별 기록 · 작업별 · 기능별 · PR별 순서로 정리한 자동 생성 기록입니다.", ""]
    for folder, title, heading in CATEGORIES:
        if f"## {heading}" not in index_markdown:
            raise RuntimeError(f"Index has no {heading} section")
        page = mapping.get(f"notion:{folder}")
        if not page:
            raise RuntimeError(f"Missing Notion category mapping for {folder}")
        lines.extend([f"### {heading}", "", f"- [{title}](https://www.notion.so/{page['id'].replace('-', '')})", ""])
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
    sync_notes(client, args.analysis, args.mapping, parent, repository, branch)
    mapping = organize_pages(client, args.analysis, args.mapping, parent, repository, branch)
    sync_parent_navigation(client, args.analysis / "README.md", mapping, parent)


if __name__ == "__main__":
    main()
