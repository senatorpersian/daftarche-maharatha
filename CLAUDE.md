# CLAUDE.md — Claude Code Instructions

This repository is ready for **Claude Code** (`~/.claude/skills/` or `.claude/skills/`).

- All 2,074 skills live under `skills/<skill-name>/SKILL.md` and conform to `agentskills-v1`.
- Use progressive disclosure: search `catalog/skills-index.json` first and read only the relevant `skills/<skill-name>/SKILL.md` plus its `references/` when needed.
- Vendor-specific `model:` locks have been normalized into `metadata.recommended-tier` (`fast`, `balanced`, `flagship`) so skills work cleanly across Claude Haiku/Sonnet/Opus as well as any other model.
- Use `./scripts/install.sh` or `./scripts/install.ps1` to install individual skills or entire categories into `~/.claude/skills/`.
- See `AGENTS.md` for universal agent rules and `docs/fa/MULTI_MODEL_GUIDE.md` for full Persian documentation.
