#!/usr/bin/env python3
"""Basic, dependency-free checks for a project's Markdown documentation."""

from pathlib import Path
from urllib.parse import unquote
import re
import sys

ROOT = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd().resolve()
DOCS = ROOT / "docs"

FENCE_RE = re.compile(r"^[ \t]*(```+|~~~+).*?^[ \t]*\1[ \t]*$", re.MULTILINE | re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]*`")
# [text](target "optional title"); target may be wrapped in angle brackets.
LINK_RE = re.compile(
    r"!?\[[^\]]*\]\(\s*(<[^>\n]*>|[^)\s]+)"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^)]*\)))?\s*\)"
)
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*#*\s*$")
SCHEME_RE = re.compile(r"^[a-zA-Z][a-zA-Z0-9+.-]*:")


def markdown_files():
    if not DOCS.exists():
        return []
    return sorted(p for p in DOCS.rglob("*.md") if p.is_file())


def strip_code(text):
    """Drop fenced blocks and inline code so their contents are not parsed."""
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("\n", text))


def check_links(path, content):
    issues = []
    for match in LINK_RE.finditer(strip_code(content)):
        raw = match.group(1).strip()
        target = raw[1:-1].strip() if raw.startswith("<") and raw.endswith(">") else raw
        if not target or target.startswith("#") or SCHEME_RE.match(target):
            continue
        target = target.split("#", 1)[0].split("?", 1)[0]
        target = unquote(target)
        if not target:
            continue
        if target.startswith("/"):
            resolved = (ROOT / target.lstrip("/")).resolve()
        else:
            resolved = (path.parent / target).resolve()
        if not resolved.exists():
            issues.append(f"broken link: {raw}")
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
        prose = strip_code(text)
        rel = path.relative_to(ROOT)
        if not text.strip():
            print(f"WARNING {rel}: empty document")
        if not re.search(r"^#\s+\S", prose, re.MULTILINE):
            print(f"WARNING {rel}: missing top-level H1 heading")
        headings = [m.group(2).casefold() for line in prose.splitlines()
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
