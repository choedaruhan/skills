# Writing Guidelines

## Audience and purpose

Every document should make clear, explicitly or implicitly:
- Who needs it.
- What question it answers.
- Whether it describes current reality, a requirement, or a proposal.

## Structure

Use a structure appropriate to the document. A useful general pattern is:

1. Purpose
2. Scope
3. Context
4. Main content
5. Examples or procedures
6. Limitations and edge cases
7. Related documents

Do not force every heading into every file.

## Quality rules

- Put the most useful information first.
- Prefer precise, direct language.
- Explain uncommon terms on first use or link to a glossary.
- Use tables for compact comparisons, not long prose.
- Use code blocks for commands, configuration, and examples.
- Include expected outcomes and failure modes in procedures.
- Mark assumptions and unresolved questions.
- Avoid marketing language, vague claims, and repeated summaries.
- Prefer stable concepts over implementation trivia unless the document is
  specifically a code-level reference.

## Examples and commands

Commands and code examples must be checked against the repository when possible.
Mark illustrative pseudocode as such. Never invent successful output.

## Quality tests

Functional quality is measurable and independent: accuracy, completeness,
consistency, precision, usefulness. Check each one separately. A document that
is accurate but incomplete fails as surely as one that is wrong, and a complete
document can still be useless.

Deep quality is judged, not measured: does it feel good to use, does it
anticipate the reader's next question, is anything on the page there for the
author's benefit rather than the reader's? Deep quality is built on functional
quality; no amount of good writing compensates for an inaccuracy.

Before finishing, ask:

- Can the intended reader find the answer without reading the whole page?
- Does every section answer the question this page's mode promises?
- What can be deleted without losing information?

## Links

Use relative links for files within the repository. Link to the authoritative
document rather than copying its content. Recheck links after moving files.
