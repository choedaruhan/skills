# Architecture Decision Records

Use an ADR for a consequential decision that is costly to reverse or affects
multiple components, interfaces, security, operations, or long-term maintenance.

Do not create an ADR for routine implementation details.

## Suggested naming

`docs/architecture/decisions/0001-short-title.md`

Use the next available number. Do not renumber existing records.

## Lifecycle

- `proposed`: under discussion.
- `accepted`: chosen and currently applicable.
- `rejected`: considered but not chosen.
- `superseded`: replaced by a later decision.
- `deprecated`: no longer applicable.

## Required content

Use `templates/adr.md`. Record context, options, decision, consequences, and
links to related decisions. When a decision changes, create a new ADR and mark
the old one superseded rather than silently rewriting history.
