# Skills

Agent Skills I use and maintain. Each skill is a self-contained folder that
follows the [Agent Skills specification](https://agentskills.io/specification):
a `SKILL.md` entry point plus optional `references/`, `templates/`, and
`scripts/`.

## Skills

| Skill | What it does |
|---|---|
| [project-documentation](project-documentation/) | Creates, organizes, and maintains a project's `docs/` using Diátaxis modes, a Core + Optional structure, and a link/orphan validator. |

## Install

Clone the repository, then link the skill folder you want into your agent's
skill root:

```bash
git clone https://github.com/choidaruhan/skills.git ~/Code/skills
ln -s ~/Code/skills/project-documentation \
  ~/.config/opencode/skills/project-documentation
```

Use the destination your agent reads (`~/.claude/skills`, `~/.agents/skills`,
and so on). The symlink name must match the `name` field in `SKILL.md`.

## Layout

```
skills/
└── project-documentation/
    ├── SKILL.md
    ├── LICENSE
    ├── references/
    ├── templates/
    └── scripts/
```

## License

MIT. See [LICENSE](LICENSE).
