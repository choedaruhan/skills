# Metadata Standard

Metadata is useful when documents need review, ownership, status tracking, or
automated processing. It is not mandatory for every short note.

## Optional YAML front matter

```yaml
---
title: System Architecture
type: architecture
status: draft
updated: 2026-01-31
owner: team-or-role
---
```

## Recommended fields

| Field | Required? | Meaning |
|---|---|---|
| `title` | Recommended | Human-readable document title |
| `type` | Recommended for managed docs | overview, requirement, architecture, design, specification, guide, reference, adr, plan, changelog, report |
| `status` | Optional | draft, review, approved, deprecated |
| `updated` | Optional | Last substantive update, `YYYY-MM-DD` |
| `owner` | Optional | Responsible team or role |

Do not fabricate owners, dates, versions, or approval status. Avoid metadata that
cannot be maintained reliably.

Write `type` and `status` in lowercase. The validator compares both
case-insensitively, so `Proposed` is accepted, but lowercase keeps values
consistent across documents.

## Status meanings

- `draft`: incomplete or not yet reviewed.
- `review`: ready for review or currently under review.
- `approved`: accepted as the current project-level reference.
- `deprecated`: retained for historical or compatibility reasons but no longer
  authoritative.

Decision records use a different `status` vocabulary for their lifecycle
(`proposed`, `accepted`, `rejected`, `superseded`, `deprecated`). See
`decision-records.md`. Do not mix the two vocabularies in one document set.

A document's approval status is not the implementation status of the feature it
describes. State implementation status separately where needed.
