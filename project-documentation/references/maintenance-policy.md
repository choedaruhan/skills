# Documentation Maintenance Policy

## When to review docs

Review documentation when a change affects:
- User-visible behavior or workflows.
- Public or internal interfaces and contracts.
- Architecture, dependencies, or component boundaries.
- Data models, migrations, or retention.
- Configuration, installation, deployment, or operations.
- Security assumptions, permissions, or trust boundaries.
- Development setup or test procedures.

Not every code change needs a documentation change. A local refactor with no
documented behavioral or operational impact may need no update.

A structural change is different: a new module, moved files, a schema or data
flow change, or a new external dependency updates the relevant document and any
diagram in the same change. Deferring it is how documentation starts to drift.

## Update process

1. Identify the behavior or contract changed.
2. Find the authoritative document(s).
3. Update only affected content.
4. Update indexes and cross-links if files changed.
5. Validate examples, commands, and links.
6. Report documentation that could not be verified.

## Freshness

Use `updated` metadata only when it can be maintained. Do not add automatic
"last reviewed" dates unless a real review occurred.

## Changelog and progress

Avoid maintaining duplicate project status in multiple places. If GitHub
Releases, GitLab milestones, an issue tracker, or another system is authoritative,
link to it instead of copying the full history into docs.
