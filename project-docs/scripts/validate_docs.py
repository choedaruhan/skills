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
FRONTMATTER_RE = re.compile(r"\A---[ \t]*\n(.*?)\n---[ \t]*(?:\n|\Z)", re.DOTALL)

ALLOWED_TYPES = {
    "overview", "requirement", "architecture", "design", "specification",
    "guide", "reference", "adr", "plan", "changelog", "report",
}
APPROVAL_STATUS = {"draft", "review", "approved", "deprecated"}
ADR_STATUS = {"proposed", "accepted", "rejected", "superseded", "deprecated"}
INDEX_NAMES = {"readme.md", "index.md"}
MAX_BODY_LINES = 200


def markdown_files():
    if not DOCS.exists():
        return []
    return sorted(p for p in DOCS.rglob("*.md") if p.is_file())


def strip_code(text):
    """Drop fenced blocks and inline code so their contents are not parsed."""
    return INLINE_CODE_RE.sub("", FENCE_RE.sub("\n", text))


def split_frontmatter(text):
    match = FRONTMATTER_RE.match(text)
    if not match:
        return {}, text
    fields = {}
    for line in match.group(1).splitlines():
        if line.startswith((" ", "\t", "#")) or ":" not in line:
            continue
        key, value = line.split(":", 1)
        fields[key.strip()] = value.strip().strip("\"'")
    return fields, text[match.end():]


def resolve_target(path, target):
    target = target.split("#", 1)[0].split("?", 1)[0]
    target = unquote(target)
    if not target:
        return None
    if target.startswith("/"):
        return (ROOT / target.lstrip("/")).resolve()
    return (path.parent / target).resolve()


def iter_links(content):
    for match in LINK_RE.finditer(strip_code(content)):
        raw = match.group(1).strip()
        target = raw[1:-1].strip() if raw.startswith("<") and raw.endswith(">") else raw
        if not target or target.startswith("#") or SCHEME_RE.match(target):
            continue
        yield raw, target


def check_links(path, content):
    issues = []
    referenced = set()
    for raw, target in iter_links(content):
        resolved = resolve_target(path, target)
        if resolved is None:
            continue
        referenced.add(resolved)
        if not resolved.exists():
            issues.append(f"broken link: {raw}")
    return issues, referenced


def check_frontmatter(rel, fields, body):
    issues = []
    if not fields:
        return issues
    doc_type = fields.get("type")
    status = fields.get("status")
    if doc_type and doc_type not in ALLOWED_TYPES:
        issues.append(f"unknown type: {doc_type}")
    if status:
        vocabulary = ADR_STATUS if doc_type == "adr" else APPROVAL_STATUS
        if status not in vocabulary:
            issues.append(f"status '{status}' is not valid for type '{doc_type or 'document'}'")
    updated = fields.get("updated")
    if updated and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", updated):
        issues.append(f"updated is not YYYY-MM-DD: {updated}")
    return issues


def main():
    if not DOCS.exists():
        print("ERROR: docs/ directory does not exist.")
        return 2

    docs = markdown_files()
    if not docs:
        print("WARNING: no Markdown files found under docs/")
        return 0

    warnings = 0
    failures = 0
    referenced = set()
    parsed = {}

    for path in docs:
        text = path.read_text(encoding="utf-8")
        rel = path.relative_to(ROOT)
        fields, body = split_frontmatter(text)
        parsed[path] = (rel, text, fields, body)
        issues, links = check_links(path, text)
        referenced |= links
        for issue in issues:
            failures += 1
            print(f"ERROR   {rel}: {issue}")

    for path, (rel, text, fields, body) in parsed.items():
        prose = strip_code(text)
        is_index = path.name.casefold() in INDEX_NAMES
        in_templates = "templates" in path.relative_to(DOCS).parts[:-1]

        if not text.strip():
            warnings += 1
            print(f"WARNING {rel}: empty document")
        if not re.search(r"^#\s+\S", prose, re.MULTILINE):
            warnings += 1
            print(f"WARNING {rel}: missing top-level H1 heading")

        headings = [m.group(2).casefold() for line in prose.splitlines()
                    if (m := HEADING_RE.match(line))]
        if len(headings) != len(set(headings)):
            warnings += 1
            print(f"WARNING {rel}: duplicate heading text (anchors may be ambiguous)")

        for issue in check_frontmatter(rel, fields, body):
            warnings += 1
            print(f"WARNING {rel}: {issue}")

        if not is_index and not in_templates and path not in referenced and path.parent not in referenced:
            warnings += 1
            print(f"WARNING {rel}: not linked from any document (orphan)")

        body_lines = len(body.strip().splitlines())
        if not is_index and body_lines > MAX_BODY_LINES:
            warnings += 1
            print(f"WARNING {rel}: {body_lines} body lines (target ~{MAX_BODY_LINES})")

    print(
        f"Checked {len(docs)} Markdown file(s); "
        f"{failures} broken local link(s), {warnings} warning(s)."
    )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
