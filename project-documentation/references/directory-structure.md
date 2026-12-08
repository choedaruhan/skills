# Directory Structure Standard

## Core + Optional

PDS defines a small set of common documentation concerns, not a mandatory
directory tree. Select categories based on project needs and keep navigation
simple.

### Suggested baseline

```text
docs/
├── README.md                 # Documentation index and navigation
├── overview/
│   ├── project-context.md    # Purpose, scope, current state, key constraints
│   └── glossary.md           # Domain terms, only when needed
├── requirements/
│   └── requirements.md       # Goals, behavior, constraints, acceptance criteria
├── architecture/
│   ├── overview.md           # System boundaries and major components
│   └── decisions/            # Architecture Decision Records
├── design/
│   └── ...                   # Domain, data, interface, UX, or workflow design
├── development/
│   ├── setup.md              # Local setup and development workflow
│   └── testing.md            # How to run and interpret tests
├── operations/
│   └── ...                   # Deployment, configuration, monitoring, support
├── project/
│   ├── roadmap.md            # Forward-looking plans, if maintained here
│   └── changelog.md          # Meaningful changes, if not maintained elsewhere
└── templates/
    └── ...                   # Reusable document templates
```

This is a menu, not a checklist. Omit empty or irrelevant directories.

## Optional categories

Add these only when the project warrants them:

- `api/`: public or internal API contracts.
- `data/`: schemas, migrations, data lifecycle, retention.
- `security/`: threat model, trust boundaries, permissions, incident response.
- `testing/`: test strategy, test plans, compatibility matrices.
- `deployment/`: release, infrastructure, rollback, environment topology.
- `integrations/`: external services, protocols, adapters.
- `user-guide/`: end-user instructions.
- `research/`: experiments and technical investigations.
- `reference/`: generated or exhaustive technical reference.
- `decisions/`: use `architecture/decisions/` or a project-wide location,
  but avoid maintaining two ADR repositories.

## Selection guidance

| Project situation | Likely useful documentation |
|---|---|
| Small utility or CLI | overview, setup, usage, testing |
| Library or SDK | overview, API, compatibility, examples, release |
| Web/mobile application | requirements, architecture, UX, API, data, operations |
| Backend/service | architecture, API, data, security, operations |
| Infrastructure repository | architecture, environments, deployment, recovery |
| Research/experimental project | context, hypotheses, experiments, findings |

## Naming and scale

- Prefer descriptive names over numeric prefixes. Numeric prefixes are allowed
  when the repository already uses them consistently or ordered navigation is
  genuinely useful.
- Avoid deep nesting; usually two or three directory levels are enough.
- Split a document when it has multiple audiences or unrelated responsibilities,
  not merely because it is long.
- Keep the root `README.md` focused on project introduction and quick start.
  Use `docs/README.md` as the documentation map.
- Do not create both `docs/README.md` and `docs/index.md` with overlapping roles.
- `docs/templates/` holds document templates for that project. It is unrelated
  to the `templates/` directory shipped inside this skill.
