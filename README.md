# Skills

Agent Skills I use and maintain. Each skill is a self-contained folder that
follows the [Agent Skills specification](https://agentskills.io/specification):
a `SKILL.md` entry point plus optional `references/`, `templates/`, and
`scripts/`.

## Skills

| Skill | What it does |
|---|---|
| [project-docs](project-docs/) | Creates, organizes, and maintains a project's `docs/` using Diátaxis modes, a Core + Optional structure, and a link/orphan validator. |

## Install

Clone the repository, then link the skill folder you want into your agent's
skill root:

```bash
git clone https://github.com/choedaruhan/skills.git ~/Code/skills
ln -s ~/Code/skills/project-docs \
  ~/.config/opencode/skills/project-docs
```

Use the destination your agent reads (`~/.claude/skills`, `~/.agents/skills`,
and so on). The symlink name must match the `name` field in `SKILL.md`.

Some roots do not follow symlinks; `byeoljari`, which scans
`~/.agents/skills`, is one. There the folder must be a real copy:

```bash
rm -rf ~/.agents/skills/project-docs
cp -R ~/Code/skills/project-docs ~/.agents/skills/project-docs
```

## Layout

```
skills/
└── project-docs/
    ├── SKILL.md
    ├── LICENSE
    ├── references/
    ├── templates/
    └── scripts/
```

## License

MIT. See [LICENSE](LICENSE).
