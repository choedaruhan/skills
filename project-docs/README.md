# Project Documentation Skill

A reusable Agent Skill for managing documentation in software projects of any
type. It applies the Project Documentation Standard (PDS), using a flexible
Core + Optional structure.

## Contents

- `SKILL.md`: agent entry point and workflows.
- `references/`: standards, policies, and guidance.
- `templates/`: reusable Markdown templates.
- `scripts/`: lightweight validation utilities.

## Install

The skill is developed in `Code/skills/` and installed into the agent skill
roots. Roots that follow symlinks can be linked:

```bash
ln -s "$HOME/Code/skills/project-docs" \
  "$HOME/.config/opencode/skills/project-docs"
```

Roots that do not follow symlinks (for example `byeoljari` scanning
`$HOME/.agents/skills`) need a copy instead, re-synced after each change:

```bash
rm -rf "$HOME/.agents/skills/project-docs"
cp -R "$HOME/Code/skills/project-docs" "$HOME/.agents/skills/project-docs"
```

Remove the link or copy to uninstall. The directory name must match the `name` field
in `SKILL.md`.

## Use

Ask the agent to:

- Initialize documentation for this repository.
- Organize the existing `docs/` directory.
- Document a feature or architectural decision.
- Review documentation for accuracy and consistency.
- Validate local Markdown links.

## Validation

Run against a project repository that has a `docs/` directory:

```bash
python3 scripts/validate_docs.py /path/to/project
```

The validator checks Markdown files under `docs/` for empty files, missing H1
headings, duplicate heading text, broken relative links, unknown `type` or
`status` values, invalid `updated` dates, orphan documents that no index links
to, and bodies over about 200 lines. Body length is reported once per repository
rather than once per file, and names starting with a `YYYY-MM-DD-` date are
exempt from the orphan check. Fenced code blocks and inline code are
ignored, so example links and `#` comments are not parsed as headings. Broken
links exit non-zero; the other findings print warnings. It is intentionally
basic, not a full Markdown parser or semantic accuracy checker.

The skill follows the [Agent Skills specification](https://agentskills.io/specification):
`SKILL.md` carries `name`, `description`, and `metadata`, and all supporting
material lives in `references/`, `templates/`, and `scripts/`.

## Versioning

`metadata.version` in `SKILL.md` mirrors the last release tag. Bump it only when
cutting a release, not on every commit. Releases follow SemVer and are recorded
as git tags (`v0.1.0`).

### Release checklist

1. Update `metadata.version` in `SKILL.md` and commit.
2. Tag the commit and push both:

   ```bash
   git tag vX.Y.Z
   git push origin main --tags
   ```

3. Re-copy into roots that do not follow symlinks:

   ```bash
   rm -rf "$HOME/.agents/skills/project-docs"
   cp -R "$HOME/Code/skills/project-docs" "$HOME/.agents/skills/project-docs"
   ```

4. Verify the updated skill is indexed cleanly by the agent that reads that root.

## License

MIT. See `LICENSE`.

## Standard philosophy

The directory tree is a recommendation, not a rigid requirement. Inspect the
project first, create only useful documents, preserve existing content, and
never invent implementation facts.
