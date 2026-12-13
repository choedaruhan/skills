# Cross-Reference and Traceability Rules

## Linking

- Use relative links for repository-local documents.
- Link to the canonical source for shared facts.
- Keep navigation indexes focused on useful entry points.
- Avoid circular links that add no navigational value.
- When renaming a document, update inbound links and indexes.

## Traceability

For projects with formal requirements or regulated workflows, connect:
requirement → design/specification → implementation area → test/verification.

Use stable identifiers only when they provide real value. Do not introduce
complex ID schemes into small projects.

Example:

- `REQ-AUTH-001`: users can revoke active sessions.
- Design: `design/session-management.md`
- Verification: `tests/auth/session-revocation.test.ts`

Identifiers are illustrative; adapt them to existing project conventions.

## Single source of truth

Choose one authoritative location for each fact. For example:
- Product goals belong in requirements or product context.
- Component responsibilities belong in architecture documentation.
- Exact configuration options belong in configuration reference.
- Release history belongs in the project's established changelog.

Other documents should summarize briefly and link to the authoritative source.
