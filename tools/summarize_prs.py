"""Collect private pull requests and cache evidence-based AI analyses."""

import argparse
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from tools.generate import REPOS
from tools.summarize_commits import (
    MAX_DIFF_CHARS, PROMPT_VERSION, SENSITIVE_PATH, SENSITIVE_VALUE, ask_with_fallback,
)


ORG = "26-2-CapstoneDesign"


def github_get(token, path):
    request = Request(
        f"https://api.github.com/{path}",
        headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}", "X-GitHub-Api-Version": "2026-03-10"},
    )
    try:
        with urlopen(request, timeout=60) as response:
            return json.load(response)
    except HTTPError as error:
        if error.code in (401, 403, 404):
            raise RuntimeError(f"GitHub PR access failed for {path}: HTTP {error.code}; SOURCE_REPOS_TOKEN needs Pull requests: read for both source repositories") from error
        raise


def paged(token, path):
    page = 1
    while True:
        separator = "&" if "?" in path else "?"
        batch = github_get(token, f"{path}{separator}per_page=100&page={page}")
        yield from batch
        if len(batch) < 100:
            break
        page += 1


def pr_record(repo, pr, files, commits):
    return {
        "repo": repo,
        "number": pr["number"],
        "title": pr["title"],
        "author": (pr.get("user") or {}).get("login") or "unknown",
        "created_at": pr["created_at"],
        "merged_at": pr.get("merged_at"),
        "closed_at": pr.get("closed_at"),
        "base": pr["base"]["ref"],
        "head_sha": pr["head"]["sha"],
        "updated_at": pr["updated_at"],
        "url": pr["html_url"],
        "files": [{"path": item["filename"], "status": item["status"]} for item in files],
        "commits": [item["sha"] for item in commits],
    }


def pr_diff(files):
    chunks = []
    partial = False
    for item in files:
        path = item["filename"]
        if SENSITIVE_PATH.search(path):
            partial = True
            continue
        patch = item.get("patch")
        if patch is None:
            partial = True
            continue
        chunks.append(f"--- {path} ({item['status']})\n{patch}")
    diff = SENSITIVE_VALUE.sub(r"\1[REDACTED]", "\n".join(chunks))
    return diff[:MAX_DIFF_CHARS], partial or len(diff) > MAX_DIFF_CHARS


def collect_prs(token, index_path, summary_path, claude_token, openai_token, limit=5):
    index_path, summary_path = Path(index_path), Path(summary_path)
    index = json.loads(index_path.read_text()) if index_path.exists() else {}
    summaries = json.loads(summary_path.read_text()) if summary_path.exists() else {}
    completed = 0
    for repo in REPOS:
        for pr in sorted(paged(token, f"repos/{ORG}/{repo}/pulls?state=all"), key=lambda item: item["number"]):
            key = f"{repo}/{pr['number']}"
            old = index.get(key)
            changed = not old or old.get("updated_at") != pr["updated_at"] or old.get("head_sha") != pr["head"]["sha"]
            saved = summaries.get(key, {})
            needs_summary = saved.get("prompt_version") != PROMPT_VERSION or saved.get("updated_at") != pr["updated_at"] or saved.get("head_sha") != pr["head"]["sha"]
            if not changed and not needs_summary:
                continue
            files = list(paged(token, f"repos/{ORG}/{repo}/pulls/{pr['number']}/files"))
            pr_commits = list(paged(token, f"repos/{ORG}/{repo}/pulls/{pr['number']}/commits"))
            index[key] = pr_record(repo, pr, files, pr_commits)
            index_path.parent.mkdir(parents=True, exist_ok=True)
            index_path.write_text(json.dumps(index, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
            if not needs_summary or not (claude_token or openai_token) or (limit is not None and completed >= limit):
                continue
            diff, partial = pr_diff(files)
            item = {
                "subject": pr["title"],
                "context": SENSITIVE_VALUE.sub(r"\1[REDACTED]", f"PR 본문: {(pr.get('body') or '')[:6000]}\n대상 브랜치: {pr['base']['ref']}"),
                "files": [(entry["status"], entry["filename"]) for entry in files],
            }
            if diff.strip() or item["context"].strip():
                summaries[key] = ask_with_fallback(claude_token, openai_token, item, diff, partial)
                summaries[key]["head_sha"] = pr["head"]["sha"]
                summaries[key]["updated_at"] = pr["updated_at"]
                summary_path.write_text(json.dumps(summaries, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
                completed += 1
    print(f"AI PR summaries: {completed} updated; {len(index)} PR records indexed")
    return completed


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--index", type=Path, default=Path("analysis/pr-index.json"))
    parser.add_argument("--cache", type=Path, default=Path("analysis/ai-pr-summaries.json"))
    parser.add_argument("--limit", type=int, default=5)
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()
    token = os.environ.get("SOURCE_REPOS_TOKEN")
    if not token:
        raise SystemExit("SOURCE_REPOS_TOKEN is required")
    collect_prs(token, args.index, args.cache, os.environ.get("ANTHROPIC_API_KEY"), os.environ.get("OPENAI_API_KEY"), None if args.all else args.limit)


if __name__ == "__main__":
    main()
