#!/usr/bin/env python3
"""Basic, dependency-free checks for a project's Markdown documentation."""

from pathlib import Path
import re
import sys

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
DOCS = ROOT / "docs"
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")


def markdown_files():
    if not DOCS.exists():
        return []
    return sorted(p for p in DOCS.rglob("*.md") if p.is_file())


def check_links(path, content):
    issues = []
    for target in LINK_RE.findall(content):
        target = target.strip()
        if not target or target.startswith(("http://", "https://", "mailto:", "#", "data:")):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        if not target:
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            issues.append(f"broken link: {target}")
    return issues


def main():
    if not DOCS.exists():
        print("ERROR: docs/ directory does not exist.")
        return 2

    docs = markdown_files()
    if not docs:
        print("WARNING: no Markdown files found under docs/")
        return 0

    failures = 0
    for path in docs:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        if not text.strip():
            print(f"WARNING {rel}: empty document")
        if not re.search(r"^#\s+\S", text, re.MULTILINE):
            print(f"WARNING {rel}: missing top-level H1 heading")
        headings = [m.group(2).casefold() for line in text.splitlines()
                    if (m := HEADING_RE.match(line))]
        if len(headings) != len(set(headings)):
            print(f"WARNING {rel}: duplicate heading text (anchors may be ambiguous)")
        for issue in check_links(path, text):
            failures += 1
            print(f"ERROR   {rel}: {issue}")

    print(f"Checked {len(docs)} Markdown file(s); {failures} broken local link(s).")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
