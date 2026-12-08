# Document Types

Choose document types by the question they answer.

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
