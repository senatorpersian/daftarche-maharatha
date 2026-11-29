# GitHub Copilot Instructions

This repository contains 2,074 standardized AI Agent Skills under `skills/<skill-name>/SKILL.md`.

- Discover skills via `catalog/skills-index.json` (structured JSON) or `docs/fa/CATALOG.md` (categorized Persian directory).
- Apply progressive disclosure: open only the `SKILL.md` and `references/` files required for the active task.
- All skills follow the open `agentskills.io` format (`name`, `description`, `metadata`) and are model-agnostic across GPT, Claude, Gemini, and open-weights models.
- Run `python scripts/validate_skills.py` before committing skill changes.
