# Document Types

Choose document types by the question they answer.

## Four modes

Every page serves one of four user needs. The mode decides structure, tone, and
what belongs on the page. Mixing modes is the most common documentation defect:
a tutorial that stops to explain architecture, a reference page that turns into
a tutorial, a how-to guide that teaches from zero.

| Mode | User need | Question it answers | Test |
|---|---|---|---|
| Tutorial | learning | "Teach me by doing" | A beginner completes it end to end without help |
| How-to guide | work | "How do I achieve X?" | A competent user finishes without backtracking |
| Reference | work | "What exactly is X?" | A fact is found in under 30 seconds |
| Explanation | understanding | "Why is it like this?" | The reader can restate the reasoning |

This is the Diátaxis model. Modes describe user-facing documentation. Project
records — requirements, ADRs, plans, reports — are a separate genre; do not
force them into the four modes.

Keep one mode per page. When a page needs another mode, link to a separate page
instead of blending the two.

## Document types

| Type | Main question | Typical content |
|---|---|---|
| Overview | What is this project? | purpose, scope, audience, status |
| Requirements | What must it do? | behavior, constraints, acceptance criteria |
| Architecture | What are the major parts and boundaries? | components, dependencies, data flow |
| Design | How should a specific concern work? | domain model, UX, algorithms, workflows |
| Specification | What is the exact contract or behavior? | inputs, outputs, rules, errors, edge cases |
| Guide | How does someone perform a task? | prerequisites, steps, expected result |
| Reference | What are the exact technical details? | options, fields, commands, endpoints |
| Decision record | Why was a consequential choice made? | context, options, decision, consequences |
| Plan | What work is intended and in what sequence? | scope, milestones, dependencies, risks |
| Report | What was observed or verified? | method, findings, evidence, limitations |

## Mapping types to modes

| Type | Mode |
|---|---|
| Guide, written for a newcomer | Tutorial |
| Guide, written for a competent user with a goal | How-to guide |
| Reference, Specification | Reference |
| Overview, Design | Explanation |
| Requirements, Architecture, Decision record, Plan, Report | Project record |

`Guide` is ambiguous by design. Decide whether it teaches a beginner or solves a
known problem for an experienced user, then write it as one or the other. The
two are not interchangeable, and the shared word hides the difference.

## Separate intent from reality

Use explicit language:

- **Current behavior**: verified in the implementation.
- **Required behavior**: mandated by an approved requirement.
- **Planned behavior**: intended but not yet implemented.
- **Proposal**: a suggested future direction.
- **Unknown**: not established by available evidence.

A specification may describe intended behavior. State whether it is implemented,
partially implemented, or planned.

## Avoid document sprawl

Do not create a separate file for every class, function, endpoint, or task by
default. Keep related information together until independent ownership, audience,
change frequency, or navigation needs justify a split.

A record is earned by materiality, not by the fact that a change touched
structure. Ask whether a future reader would pay to rediscover the reasoning. If
not, put the choice where the work already lives.
