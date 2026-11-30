"""Generate Obsidian and GitHub readable notes from two Git histories."""

import argparse
import hashlib
import json
import subprocess
from collections import defaultdict
from datetime import datetime
from pathlib import Path
from urllib.parse import quote
from zoneinfo import ZoneInfo


REPOS = {"FrontEnd": "FE", "BackEnd": "BE"}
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
    log = git(repo, "log", "--reverse", "--format=%H%x1f%an%x1f%ae%x1f%aI%x1f%cn%x1f%cI%x1f%s%x1e", "HEAD")
    for record in log.split("\x1e"):
        fields = record.strip("\n").split("\x1f")
        if len(fields) != 7:
            continue
        sha, author, email, authored, committer, committed, subject = fields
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


def generate(sources, output):
    output = Path(output)
    summaries_path = output / "ai-summaries.json"
    summaries = json.loads(summaries_path.read_text()) if summaries_path.exists() else {}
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
        if summary:
            evidence = []
            for path in summary["evidence_paths"]:
                file_url = f"https://github.com/{ORG}/{c['repo']}/blob/{c['sha']}/{quote(path, safe='/')}"
                evidence.append(f"[{safe(path)}]({file_url})")
            analysis = (
                "## AI 분석\n\n"
                f"- 작업: {safe(summary['work'])}\n"
                f"- 코드상 기여: {safe(summary['contribution'])}\n"
                f"- 근거 파일: {', '.join(evidence) if evidence else '확인 가능한 텍스트 diff 없음'}\n"
                + ("- 분석 범위: 큰 변경 또는 민감 파일을 제외한 일부 diff\n" if summary.get("partial") else "")
                + "\nAI 요약은 코드 변경 기준이며 실제 담당 범위·성과는 별도 확인이 필요합니다.\n"
            )
        else:
            analysis = "## 해석\n\n실행 흐름과 변경 이유는 관련 코드·PR·이슈를 확인한 뒤 [작업 문서](../work/README.md)에 기록합니다.\n"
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
            if summary:
                lines.append(f"  - AI 작업: {safe(summary['work'])} · 코드상 기여: {safe(summary['contribution'])}")
        write(output / "people" / f"{pid}.md", "\n".join(lines) + "\n")

    for month, entries in sorted(months.items()):
        lines = [f"# {month} 작업 기록", ""]
        for c in entries:
            lines.append(f"- {kst(c['authored'])} · [{safe(person_display(c['author'], c['email']))}](../people/{c['person_id']}.md) · {c['repo']} · [{safe(c['subject']) or c['sha'][:12]}](../commits/{c['filename']})")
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
