"""Generate Obsidian and GitHub readable notes from two Git histories."""

import argparse
import hashlib
import json
import re
import subprocess
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo


REPOS = {"FrontEnd": "FE", "BackEnd": "BE"}
SOURCE_DOCS = {
    "FrontEnd": {"work": "ai_team_docs/docs/worklogs", "features": "ai_team_docs/docs/features"},
    "BackEnd": {"work": "youth-guide-api/docs/worklogs", "features": "youth-guide-api/docs/features"},
}
ORG = "26-2-CapstoneDesign"
KST = ZoneInfo("Asia/Seoul")

# GitHub resolves each pair to the same account on the linked example commits.
# See docs/author-identities.md before adding another alias.
AUTHOR_IDENTITIES = {
    ("hyewon", "f881a6b1d13ee1ec"): ("kkland100", "kkland100"),
    ("kklannd100", "f881a6b1d13ee1ec"): ("kkland100", "kkland100"),
    ("ta4oozlp719", "996c224fd139f613"): ("hyelin93", "김혜린"),
    ("김혜린", "e9e7d0567ec44370"): ("hyelin93", "김혜린"),
    ("kimjungbin", "9e30ceabdd4f5829"): ("qwerpoiu1020", "KimJungbin"),
    ("qwerpoiu1020", "9e30ceabdd4f5829"): ("qwerpoiu1020", "KimJungbin"),
}


def git(repo, *args):
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def safe(value):
    return value.replace("\\", "\\\\").replace("[", "\\[").replace("]", "\\]").replace("\n", " ").strip()


def commits(repo):
    log = git(repo, "log", "--reverse", "--format=%H%x1f%an%x1f%ae%x1f%aI%x1f%cn%x1f%cI%x1f%s%x1f%b%x1e", "HEAD")
    for record in log.split("\x1e"):
        fields = record.strip("\n").split("\x1f")
        if len(fields) != 8:
            continue
        sha, author, email, authored, committer, committed, subject, body = fields
        parents = git(repo, "rev-list", "--parents", "-n", "1", sha).strip().split()[1:]
        if parents:
            changes = git(repo, "diff", "--name-status", "-M", parents[0], sha)
        else:
            changes = git(repo, "diff-tree", "--root", "--no-commit-id", "--name-status", "-r", sha)
        files = []
        for line in changes.splitlines():
            parts = line.split("\t")
            if len(parts) >= 2:
                files.append((parts[0], parts[-1]))
        yield {
            "sha": sha,
            "author": author,
            "email": email,
            "authored": authored,
            "committer": committer,
            "committed": committed,
            "subject": subject,
            "context": body.strip(),
            "files": files,
            "parents": parents,
        }


def kst(value):
    return parse_date(value).astimezone(KST).strftime("%Y-%m-%d %H:%M KST")


def parse_date(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def author_identity(author, email):
    fingerprint = hashlib.sha256(email.strip().casefold().encode()).hexdigest()[:16]
    return AUTHOR_IDENTITIES.get((author.strip().casefold(), fingerprint))


def person_id(author, email):
    key = (author or email).strip().casefold()
    identity = author_identity(author, email)
    return hashlib.sha256((f"github:{identity[0]}" if identity else key).encode()).hexdigest()[:12]


def person_display(author, email):
    identity = author_identity(author, email)
    return identity[1] if identity else author


def write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if not path.exists() or path.read_text() != content:
        path.write_text(content)


def curated_documents(output, folder):
    documents = []
    for path in (output / folder).glob("*.md"):
        if path.name in {"README.md", "TEMPLATE.md"}:
            continue
        title = next((line[2:].strip() for line in path.read_text().splitlines() if line.startswith("# ")), path.stem)
        documents.append((title, path.name))
    return sorted(documents, key=lambda item: (item[0].casefold(), item[1].casefold()))


def document_metadata(markdown):
    match = re.search(r"```yaml\s*\n(.*?)\n```", markdown, re.DOTALL)
    if not match:
        return {}
    metadata = {}
    for line in match.group(1).splitlines():
        field = re.fullmatch(r"([a-z_]+):\s*(.*)", line)
        if field:
            value = field.group(2).strip()
            metadata[field.group(1)] = value[1:-1] if len(value) > 1 and value[0] == value[-1] and value[0] in "\"'" else value
    return metadata


def document_title(markdown, fallback):
    return next((line[2:].strip() for line in markdown.splitlines() if line.startswith("# ")), fallback)


def document_id(value):
    return re.sub(r"[^A-Za-z0-9_-]+", "-", value).strip("-")


def documented_connections(markdown):
    block = re.search(r"```yaml\s*\n(.*?)\n```", markdown, re.DOTALL)
    if not block:
        return []
    section = re.search(r"(?m)^connections:\s*\n((?:[ \t]+.*\n?)*)", block.group(1))
    if not section:
        return []
    pairs = re.findall(r"(?m)^\s+- from:\s*\{path:\s*([^,}]+)[^\n]*\n\s+to:\s*\{path:\s*([^,}]+)", section.group(1))
    return [(start.strip().strip("\"'"), end.strip().strip("\"'")) for start, end in pairs]


def generate_source_analysis(sources, output, all_commits):
    """Index source-owned work and feature records without claiming their status is verified here."""
    changed = defaultdict(list)
    for commit in all_commits:
        for _, path in commit["files"]:
            changed[(commit["repo"], path)].append(commit)
    work = defaultdict(list)
    features = defaultdict(list)
    for repo_name, repo in sources.items():
        for kind in ("work", "features"):
            for path in sorted((Path(repo) / SOURCE_DOCS[repo_name][kind]).glob("*.md")):
                markdown = path.read_text(errors="replace")
                metadata = document_metadata(markdown)
                expected = "session" if kind == "work" else "feature"
                if metadata.get("record_type") != expected or metadata.get("template") == "true":
                    continue
                record_id = metadata.get("task_id" if kind == "work" else "feature_id")
                if not record_id or record_id == "null" or not document_id(record_id):
                    continue
                relative = path.relative_to(repo).as_posix()
                item = {"repo": repo_name, "path": relative, "title": document_title(markdown, path.stem), "metadata": metadata, "commits": changed[(repo_name, relative)], "connections": documented_connections(markdown)}
                key = (repo_name, record_id) if kind == "work" else record_id
                (work if kind == "work" else features)[key].append(item)

    generated = {"work": set(), "features": set()}
    work_names = {key: f"AUTO-{REPOS[key[0]]}-{document_id(key[1])}.md" for key in work}
    feature_names = {key: f"AUTO-{document_id(key)}.md" for key in features}

    def source_link(item):
        head = git(sources[item["repo"]], "rev-parse", "HEAD").strip()
        return f"https://github.com/{ORG}/{item['repo']}/blob/{head}/{quote(item['path'], safe='/')}"

    def commit_lines(items):
        found = {commit["sha"]: commit for item in items for commit in item["commits"]}
        lines = []
        for commit in sorted(found.values(), key=lambda c: (parse_date(c["authored"]), c["sha"])):
            lines.append(f"- {kst(commit['authored'])} · [{safe(person_display(commit['author'], commit['email']))}](../people/{commit['person_id']}.md) · [{safe(commit['subject']) or commit['sha'][:12]}](../commits/{commit['filename']})")
        return lines or ["- 원본 문서의 변경 커밋을 현재 수집 브랜치에서 찾지 못함"]

    for key, items in work.items():
        items.sort(key=lambda item: (item["metadata"].get("recorded_at", ""), item["path"]))
        latest = items[-1]
        metadata = latest["metadata"]
        filename = work_names[key]
        generated["work"].add(filename)
        lines = [f"# {safe(latest['title'])}", "", f"- 저장소: {key[0]}", f"- 작업 ID: `{safe(key[1])}`", f"- 원본 기록 시각: {safe(metadata.get('recorded_at', '미기록'))}"]
        for status in ("implementation_status", "work_status", "verification_status", "integration_status", "deployment_status"):
            if metadata.get(status):
                lines.append(f"- 원본 문서의 {status}: `{safe(metadata[status])}`")
        feature_id = metadata.get("feature_id")
        if feature_id in feature_names:
            lines.append(f"- 관련 기능: [{safe(feature_id)}](../features/{feature_names[feature_id]})")
        lines.extend(["", "## 작업 분석", "", safe(metadata.get("summary_ko", "원본 문서에 요약이 없습니다.")), "", "## 원본 작업 기록", ""])
        for item in items:
            lines.append(f"- {safe(item['metadata'].get('recorded_at', '시각 미기록'))} · [{safe(item['title'])}]({source_link(item)})")
        lines.extend(["", "## 기록 문서 변경 커밋", "", *commit_lines(items), "", "상태와 설명은 원본 작업 기록의 주장입니다. 실행 여부와 실제 담당 범위는 연결된 코드·검증 기록에서 확인하세요.", ""])
        write(output / "work" / filename, "\n".join(lines))

    for feature_id, items in features.items():
        items.sort(key=lambda item: (item["repo"], item["path"]))
        filename = feature_names[feature_id]
        generated["features"].add(filename)
        lines = [f"# {safe(items[0]['title'])}", "", f"- 기능 ID: `{safe(feature_id)}`", "", "## 저장소별 기능 분석", ""]
        for item in items:
            metadata = item["metadata"]
            lines.extend([f"### {item['repo']}", "", safe(metadata.get("summary_ko", "원본 문서에 요약이 없습니다.")), ""])
            for status in ("implementation_status", "verification_status", "integration_status", "deployment_status"):
                if metadata.get(status):
                    lines.append(f"- 원본 문서의 {status}: `{safe(metadata[status])}`")
            lines.extend([f"- [원본 기능 문서]({source_link(item)})", ""])
            if item["connections"]:
                lines.extend(["문서화된 코드 연결:", ""])
                lines.extend(f"- {safe(start)} → {safe(end)}" for start, end in item["connections"])
                lines.append("")
        related = [(key, name) for key, name in work_names.items() if any(item["metadata"].get("feature_id") == feature_id for item in work[key])]
        lines.extend(["## 관련 작업", ""])
        lines.extend(f"- [{safe(key[1])}](../work/{name})" for key, name in sorted(related))
        if not related:
            lines.append("- 연결된 작업 기록 없음")
        lines.extend(["", "## 기록 문서 변경 커밋", "", *commit_lines(items), "", "기능 상태와 설명은 원본 기능 문서의 기록입니다. 원본 문서의 코드 연결·검증 근거를 함께 확인하세요.", ""])
        write(output / "features" / filename, "\n".join(lines))

    for folder, filenames in generated.items():
        for path in (output / folder).glob("AUTO-*.md"):
            if path.name not in filenames:
                path.unlink()


def generate_pr_analysis(output, index, summaries, all_commits, people):
    known_commits = {(item["repo"], item["sha"]): item for item in all_commits}
    accounts = {}
    for pid, entries in people.items():
        for item in entries:
            identity = author_identity(item["author"], item["email"])
            if identity:
                accounts[identity[0].casefold()] = pid
            accounts[item["author"].casefold()] = pid
    pr_entries = sorted(index.values(), key=lambda item: (parse_date(item["created_at"]), item["repo"], item["number"]))
    expected = set()
    for pr in pr_entries:
        filename = f"{REPOS[pr['repo']]}-{pr['number']}.md"
        expected.add(filename)
        summary = summaries.get(f"{pr['repo']}/{pr['number']}", {})
        author = safe(pr["author"])
        pid = accounts.get(pr["author"].casefold())
        author_link = f"[{author}](../people/{pid}.md)" if pid else f"[{author}](https://github.com/{quote(pr['author'])})"
        lines = [f"# PR #{pr['number']}: {safe(pr['title'])}", "", f"- 저장소: {pr['repo']}", f"- 작성자: {author_link}", f"- 생성 시각: {kst(pr['created_at'])}", f"- 병합 시각: {kst(pr['merged_at']) if pr.get('merged_at') else '병합되지 않음'}", f"- 대상 브랜치: `{safe(pr['base'])}`", f"- 원본: [PR #{pr['number']}]({pr['url']})", ""]
        for field, heading in (("why", "왜"), ("what", "무엇을"), ("how", "어떻게")):
            lines.extend([f"**{heading}**: {safe(summary.get(field, '분석 대기'))}", ""])
        lines.extend(["## 근거", ""])
        for path in summary.get("evidence_paths", []):
            url = f"https://github.com/{ORG}/{pr['repo']}/blob/{pr['head_sha']}/{quote(path, safe='/')}"
            lines.append(f"- [{safe(path)}]({url})")
        if not summary.get("evidence_paths"):
            lines.append("- 변경 파일의 텍스트 diff에서 직접 근거를 지정하지 못함")
        if summary.get("partial"):
            lines.append("- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff")
        lines.extend(["", "## 연결된 커밋", ""])
        for sha in pr.get("commits", []):
            commit = known_commits.get((pr["repo"], sha))
            if commit:
                lines.append(f"- [{safe(commit['subject']) or sha[:12]}](../commits/{commit['filename']})")
            else:
                lines.append(f"- [커밋 `{sha[:12]}`](https://github.com/{ORG}/{pr['repo']}/commit/{sha}) · 현재 수집 브랜치 밖")
        if not pr.get("commits"):
            lines.append("- 연결된 커밋을 찾지 못함")
        lines.extend(["", "분석은 PR 본문과 변경 파일 기준입니다. 병합 여부는 위 상태를 확인하세요.", ""])
        write(output / "pull-requests" / filename, "\n".join(lines))
    for path in (output / "pull-requests").glob("*.md"):
        if path.name != "README.md" and path.name not in expected:
            path.unlink()
    lines = ["# PR별 분석", "", "생성 시각 기준 오름차순입니다. 각 PR의 왜·무엇을·어떻게와 연결된 커밋을 확인할 수 있습니다.", ""]
    for pr in pr_entries:
        filename = f"{REPOS[pr['repo']]}-{pr['number']}.md"
        lines.append(f"- {kst(pr['created_at'])} · {pr['repo']} · [#{pr['number']} {safe(pr['title'])}]({filename})")
    write(output / "pull-requests" / "README.md", "\n".join(lines))
    return pr_entries


def generate(sources, output):
    output = Path(output)
    summaries_path = output / "ai-summaries.json"
    summaries = json.loads(summaries_path.read_text()) if summaries_path.exists() else {}
    pr_index_path = output / "pr-index.json"
    pr_summary_path = output / "ai-pr-summaries.json"
    pr_index = json.loads(pr_index_path.read_text()) if pr_index_path.exists() else {}
    pr_summaries = json.loads(pr_summary_path.read_text()) if pr_summary_path.exists() else {}
    all_commits = []
    snapshots = []
    for name, repo in sorted(sources.items()):
        prefix = REPOS[name]
        head = git(repo, "rev-parse", "HEAD").strip()
        snapshots.append(f"- {name}: [`{head[:12]}`](https://github.com/{ORG}/{name}/commit/{head})")
        for commit in commits(repo):
            commit["repo"] = name
            commit["prefix"] = prefix
            commit["person_id"] = person_id(commit["author"], commit["email"])
            commit["filename"] = f"{prefix}-{commit['sha']}.md"
            all_commits.append(commit)

    all_commits.sort(key=lambda c: (parse_date(c["authored"]), c["repo"], c["sha"]))
    people = defaultdict(list)
    months = defaultdict(list)
    for c in all_commits:
        people[c["person_id"]].append(c)
        month = parse_date(c["authored"]).astimezone(KST).strftime("%Y-%m")
        months[month].append(c)
        file_lines = []
        for status, path in sorted(c["files"], key=lambda item: item[1].casefold()):
            file_url = f"https://github.com/{ORG}/{c['repo']}/blob/{c['sha']}/{quote(path, safe='/')}"
            file_lines.append(f"- `{status}` [{safe(path)}]({file_url})")
        summary = summaries.get(f"{c['repo']}/{c['sha']}")
        if summary and all(summary.get(field) for field in ("why", "what", "how")):
            evidence = []
            for path in summary["evidence_paths"]:
                file_url = f"https://github.com/{ORG}/{c['repo']}/blob/{c['sha']}/{quote(path, safe='/')}"
                evidence.append(f"[{safe(path)}]({file_url})")
            analysis = (
                "**왜**: " + safe(summary['why']) + "\n\n"
                "**무엇을**: " + safe(summary['what']) + "\n\n"
                "**어떻게**: " + safe(summary['how']) + "\n\n"
                f"- 근거 파일: {', '.join(evidence) if evidence else '확인 가능한 텍스트 diff 없음'}\n"
                + ("- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff\n" if summary.get("partial") else "")
                + "\nAI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.\n"
            )
        else:
            analysis = "**왜**: 분석 대기\n\n**무엇을**: 분석 대기\n\n**어떻게**: 분석 대기\n"
        note = (
            f"# {safe(c['subject']) or c['sha'][:12]}\n\n"
            f"- 저장소: [{c['repo']}](https://github.com/{ORG}/{c['repo']})\n"
            f"- 작성자: [{safe(c['author'])}](../people/{c['person_id']}.md)\n"
            f"- 작성 시각: {kst(c['authored'])} (`{c['authored']}`)\n"
            f"- 커밋 시각: {kst(c['committed'])} (`{c['committed']}`)\n"
            f"- 커미터: {safe(c['committer'])}\n"
            f"- 원본: [커밋 `{c['sha']}`](https://github.com/{ORG}/{c['repo']}/commit/{c['sha']})\n\n"
            f"## 변경 파일\n\n" + ("\n".join(file_lines) if file_lines else "- 변경 파일 없음 (병합 커밋일 수 있음)") + "\n\n"
            + analysis
        )
        write(output / "commits" / c["filename"], note)

    pr_by_person = defaultdict(list)
    pr_by_month = defaultdict(list)
    account_to_pid = {}
    for pid, entries in people.items():
        for entry in entries:
            account_to_pid[entry["author"].casefold()] = pid
            identity = author_identity(entry["author"], entry["email"])
            if identity:
                account_to_pid[identity[0].casefold()] = pid
    for pr in pr_index.values():
        pid = account_to_pid.get(pr["author"].casefold())
        if pid:
            pr_by_person[pid].append(pr)
        month = parse_date(pr["created_at"]).astimezone(KST).strftime("%Y-%m")
        pr_by_month[month].append(pr)

    for pid, entries in people.items():
        name = safe(person_display(entries[-1]["author"], entries[-1]["email"]))
        aliases = sorted({c["author"] for c in entries}, key=str.casefold)
        lines = [f"# {name}", "", f"기록된 커밋: {len(entries)}개. 공동 작업과 리뷰 기여는 별도 근거가 있을 때 [작업 문서](../work/README.md)에 기록합니다.", ""]
        if len(aliases) > 1:
            lines.extend(["Git 작성자 이름: " + ", ".join(safe(alias) for alias in aliases) + ". [계정 연결 근거](../../docs/author-identities.md)", ""])
        lines.extend(["## 커밋", ""])
        for c in entries:
            lines.append(f"- {kst(c['authored'])} · {c['repo']} · [{safe(c['subject']) or c['sha'][:12]}](../commits/{c['filename']})")
            summary = summaries.get(f"{c['repo']}/{c['sha']}")
            if summary and all(summary.get(field) for field in ("why", "what", "how")):
                lines.extend([
                    f"  - **왜**: {safe(summary['why'])}",
                    f"  - **무엇을**: {safe(summary['what'])}",
                    f"  - **어떻게**: {safe(summary['how'])}",
                ])
        if pr_by_person[pid]:
            lines.extend(["", "## PR", ""])
            for pr in sorted(pr_by_person[pid], key=lambda item: (parse_date(item["created_at"]), item["repo"], item["number"])):
                lines.append(f"- {kst(pr['created_at'])} · {pr['repo']} · [#{pr['number']} {safe(pr['title'])}](../pull-requests/{REPOS[pr['repo']]}-{pr['number']}.md)")
        write(output / "people" / f"{pid}.md", "\n".join(lines) + "\n")

    for month, entries in sorted(months.items()):
        lines = [f"# {month} 작업 기록", ""]
        for c in entries:
            lines.append(f"- {kst(c['authored'])} · [{safe(person_display(c['author'], c['email']))}](../people/{c['person_id']}.md) · {c['repo']} · [{safe(c['subject']) or c['sha'][:12]}](../commits/{c['filename']})")
        if pr_by_month[month]:
            lines.extend(["", "## PR", ""])
            for pr in sorted(pr_by_month[month], key=lambda item: (parse_date(item["created_at"]), item["repo"], item["number"])):
                lines.append(f"- {kst(pr['created_at'])} · {pr['repo']} · [#{pr['number']} {safe(pr['title'])}](../pull-requests/{REPOS[pr['repo']]}-{pr['number']}.md)")
        write(output / "timeline" / f"{month}.md", "\n".join(lines) + "\n")

    expected = {
        "commits": {c["filename"] for c in all_commits},
        "people": {f"{pid}.md" for pid in people},
        "timeline": {f"{month}.md" for month in months},
    }
    for folder, filenames in expected.items():
        for path in (output / folder).glob("*.md"):
            if path.name not in filenames:
                path.unlink()

    generate_source_analysis(sources, output, all_commits)
    pr_entries = generate_pr_analysis(output, pr_index, pr_summaries, all_commits, people)

    lines = ["# YouthGuide 작업 기록", "", "FrontEnd와 BackEnd의 `develop` 브랜치 커밋을 기준으로 생성한 기록입니다. 시각은 한국 시간으로 표시하고 커밋에는 원본 시간대를 함께 보존합니다.", "", "## 멤버", ""]
    for pid, entries in sorted(people.items(), key=lambda item: person_display(item[1][-1]["author"], item[1][-1]["email"]).casefold()):
        lines.append(f"- [{safe(person_display(entries[-1]['author'], entries[-1]['email']))}](people/{pid}.md) · 커밋 {len(entries)}개")
    lines.extend(["", "## 월별 기록", ""])
    for month in sorted(months):
        lines.append(f"- [{month}](timeline/{month}.md) · 커밋 {len(months[month])}개")
    for heading, folder, label in (("작업별", "work", "작업별 분석"), ("기능별", "features", "기능별 분석")):
        lines.extend(["", f"## {heading}", "", f"- [{label}]({folder}/README.md)"])
        for title, filename in curated_documents(output, folder):
            lines.append(f"- [{safe(title)}]({folder}/{quote(filename, safe='-_.')})")
    lines.extend(["", "## PR별", "", f"- [PR별 분석](pull-requests/README.md) · PR {len(pr_entries)}개"])
    lines.extend(["", "## 분석 기준", "", *snapshots, ""])
    write(output / "README.md", "\n".join(lines))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frontend", type=Path, required=True)
    parser.add_argument("--backend", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("analysis"))
    args = parser.parse_args()
    generate({"FrontEnd": args.frontend, "BackEnd": args.backend}, args.output)


if __name__ == "__main__":
    main()
