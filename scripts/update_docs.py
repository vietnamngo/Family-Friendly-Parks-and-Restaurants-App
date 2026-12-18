#!/usr/bin/env python3
"""Keep CHANGELOG.md and the README's Tools list up to date.

Run by .github/workflows/changelog.yml on every push, with the path of the
GitHub push event as its only argument. It can also run by hand without one:
then it only rebuilds the Tools list.

A "tool" is anything directly inside the tools/ folder: a file, or a folder.
Its description is the first plain line of its README.md (for a folder) or
the first comment or text line of the file itself.
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
TOOLS = ROOT / "tools"
README = ROOT / "README.md"
CHANGELOG = ROOT / "CHANGELOG.md"
START, END = "<!-- TOOLS:START -->", "<!-- TOOLS:END -->"
PACIFIC = ZoneInfo("America/Los_Angeles")
LOG_HEAD = "# Changelog\n\nEvery change pushed to this repository, newest first. This file is updated automatically.\n"


def describe(path: Path) -> str:
    src = path / "README.md" if path.is_dir() else path
    try:
        lines = src.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return "No description yet."
    for raw in lines:
        line = raw.strip()
        m = re.match(r"<title>(.*?)</title>", line, re.I)
        if m:
            return m.group(1).strip()
        line = re.sub(r"^(#!.*|<!doctype.*|<!--|-->|#+|//+|/\*+|\*+/?|--|\"\"\"|''')\s*", "", line, flags=re.I).strip()
        if line and not line.startswith("<"):
            return line.rstrip("*/ -").strip() or "No description yet."
    return "No description yet."


def tools():
    if not TOOLS.is_dir():
        return []
    return sorted((p for p in TOOLS.iterdir() if not p.name.startswith(".") and p.name != "README.md"), key=lambda p: p.name.lower())


def update_readme():
    items = tools()
    body = "\n".join(
        f"- **[{p.name}](tools/{p.name})**: {describe(p)}" for p in items
    ) or "_No tools yet. Add a file or folder to `tools/` and it will be listed here._"
    section = f"{START}\n{body}\n{END}"
    text = README.read_text(encoding="utf-8") if README.exists() else "# Family-Friendly-Parks-and-Restaurants-App\n"
    if START in text and END in text:
        text = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda _: section, text, flags=re.S)
    else:
        text = text.rstrip() + "\n\n## Tools\n\n" + section + "\n"
    README.write_text(text, encoding="utf-8")


def files_from_git(sha: str):
    """File lists for a commit, for pushes where GitHub leaves them out."""
    try:
        out = subprocess.run(["git", "show", "--no-renames", "--name-status", "--format=", sha],
                             cwd=ROOT, capture_output=True, text=True, check=True).stdout
    except (OSError, subprocess.CalledProcessError):
        return [], [], []
    added, modified, removed = [], [], []
    for line in out.splitlines():
        status, _, path = line.partition("\t")
        {"A": added, "D": removed}.get(status[:1], modified).append(path)
    return added, modified, removed


def tool_name(path: str):
    parts = path.split("/")
    return parts[1] if len(parts) > 1 and parts[0] == "tools" and parts[1] != "README.md" else None


def entries(event: dict, seen: str = "") -> str:
    branch = event.get("ref", "").removeprefix("refs/heads/")
    repo = event.get("repository", {}).get("html_url", "")
    out = []
    for c in reversed(event.get("commits", [])):
        msg = c.get("message", "")
        if "[skip changelog]" in msg or (c.get("id") and f"/commit/{c['id']})" in seen):
            continue
        title, _, rest = msg.partition("\n")
        when = c.get("timestamp") or datetime.now(timezone.utc).isoformat()
        try:
            when = pacific(datetime.fromisoformat(when.replace("Z", "+00:00")))
        except ValueError:
            pass
        sha = c.get("id", "")[:7]
        link = f"[`{sha}`]({repo}/commit/{c.get('id')})" if repo and sha else f"`{sha}`"
        author = c.get("author", {}).get("username") or c.get("author", {}).get("name", "unknown")
        lines = [f"### {when} · `{branch}` · {author}", "", f"**{title.strip()}** ({link})"]
        if rest.strip():
            lines += ["", rest.strip()]
        added, modified, removed = c.get("added", []), c.get("modified", []), c.get("removed", [])
        if not (added or modified or removed) and c.get("id"):
            added, modified, removed = files_from_git(c["id"])
        new_tools = sorted({t for t in map(tool_name, added) if t})
        gone_tools = sorted({t for t in map(tool_name, removed) if t and not (TOOLS / t).exists()})
        if new_tools or gone_tools:
            lines.append("")
            lines += [f"- Added tool **{t}**" for t in new_tools if (TOOLS / t).exists()]
            lines += [f"- Removed tool **{t}**" for t in gone_tools]
        for label, files in (("Added", added), ("Changed", modified), ("Removed", removed)):
            if files:
                lines += ["", f"{label}: " + ", ".join(f"`{f}`" for f in files)]
        out.append("\n".join(lines) + "\n")
    return "\n".join(out)


def pacific(dt: datetime) -> str:
    """A time as shown in the log: Pacific time, labelled PST or PDT."""
    return dt.astimezone(PACIFIC).strftime("%Y-%m-%d %H:%M %Z")


def to_pacific(text: str) -> str:
    """Rewrite any older headings written in UTC or with an offset into Pacific time."""
    def fix(m):
        tz = m.group(2)
        off = timezone.utc if tz == "UTC" else datetime.strptime(tz[3:].replace(":", ""), "%z").tzinfo
        return "### " + pacific(datetime.strptime(m.group(1), "%Y-%m-%d %H:%M").replace(tzinfo=off))
    return re.sub(r"^### (\d{4}-\d\d-\d\d \d\d:\d\d) (UTC(?:[+-]\d\d:\d\d)?)(?= )", fix, text, flags=re.M)


def update_changelog(event: dict):
    old = to_pacific(CHANGELOG.read_text(encoding="utf-8")) if CHANGELOG.exists() else LOG_HEAD
    new = entries(event, old)
    if not new:
        CHANGELOG.write_text(old, encoding="utf-8")
        return
    rest = old[len(LOG_HEAD):] if old.startswith(LOG_HEAD) else old
    CHANGELOG.write_text(LOG_HEAD + "\n" + new + ("\n" + rest.lstrip("\n") if rest.strip() else ""), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) > 1 and os.path.exists(sys.argv[1]):
        with open(sys.argv[1], encoding="utf-8") as f:
            update_changelog(json.load(f))
    update_readme()
