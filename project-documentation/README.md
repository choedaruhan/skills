# Project Documentation Skill

A reusable Agent Skill for managing documentation in software projects of any
type. It applies the Project Documentation Standard (PDS), using a flexible
Core + Optional structure.

## Contents

- `SKILL.md`: agent entry point and workflows.
- `references/`: standards, policies, and guidance.
- `templates/`: reusable Markdown templates.
- `scripts/`: lightweight validation utilities.

## Use

Install this directory in an Agent Skills-compatible location supported by
your agent. The exact installation path varies by agent.

Ask the agent to:
- Initialize documentation for this repository.
- Organize the existing `docs/` directory.
- Document a feature or architectural decision.
- Review documentation for accuracy and consistency.
- Validate local Markdown links.

## Validation

Run from the repository root:

```bash
python3 /path/to/project-documentation/scripts/validate_docs.py .
```

The validator checks Markdown files under `docs/` for empty files, missing H1
headings, duplicate heading text, and broken relative links. It is intentionally
a basic check, not a full Markdown parser or semantic accuracy checker.

## Standard philosophy

The directory tree is a recommendation, not a rigid requirement. Inspect the
project first, create only useful documents, preserve existing content, and
never invent implementation facts.
