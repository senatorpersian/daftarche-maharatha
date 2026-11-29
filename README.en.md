<div align="center">

# 📚 Daftarche-ye Maharatha (دفترچهٔ مهارت‌ها)

### **2,074 Standardized, Model-Agnostic AI Agent Skills** — Built on the Open `agentskills.io` Standard

[![Skills Count](https://img.shields.io/badge/Skills-2%2C074_Verified-00C853?style=for-the-badge)](docs/fa/CATALOG.md)
[![Standard](https://img.shields.io/badge/Standard-AgentSkills_v1-2979FF?style=for-the-badge)](docs/fa/SKILL_STANDARD.md)
[![Compatibility](https://img.shields.io/badge/Models-Gemini_%7C_Claude_%7C_GPT_%7C_Local-8A63D2?style=for-the-badge)](docs/en/MULTI_MODEL_GUIDE.md)
[![QA](https://img.shields.io/badge/Validation-0_Errors-00E5FF?style=for-the-badge)](scripts/validate_skills.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)](LICENSE)

[🇮🇷 نسخهٔ فارسی (Persian README)](README.md) • [📚 Persian Full Catalog](docs/fa/CATALOG.md) • [🤖 Multi-Model Guide](docs/en/MULTI_MODEL_GUIDE.md)

</div>

---

## Overview

**Daftarche-ye Maharatha** (Persian for *Handbook of Skills*) is a curated, audited, and standardized collection of **2,074 AI Agent Skills** across 14 engineering, 3D/CAD, game development, robotics, cybersecurity, database, AI agent, DevOps, science, and business domains.

Every single skill has been audited and normalized to follow the open **Agent Skills (`agentskills.io`)** specification with **Progressive Disclosure** and **zero single-vendor lock-in**, so it runs cleanly across **Google Antigravity / Gemini CLI**, **Anthropic Claude Code**, **OpenAI Codex / ChatGPT**, **Cursor**, **GitHub Copilot**, **Windsurf**, **Cline / Roo Code**, **OpenCode**, **Goose**, and **local models (Ollama / LM Studio)**.

## What Was Standardized

Running our automated QA suite against the raw skill collection caught and resolved **599 portability and spec issues**:

- **Removed vendor model locks:** Eliminated hardcoded top-level `model: sonnet | opus | haiku` from 93 skills and mapped them to capability-tier hints (`metadata.recommended-tier`: `fast`, `balanced`, `flagship`).
- **Repaired missing frontmatter:** Generated valid YAML frontmatter for 26 skills missing headers and excluded the broken `bad-frontmatter` test fixture.
- **Unified naming:** Enforced strict lowercase `kebab-case` matching between directory names and `name:` fields across 401 mismatched skills (preserving `metadata.original-name`).
- **YAML & encoding hygiene:** Removed UTF-8 BOM, fixed `+description:` typo, quoted colons in single-line descriptions, and capped oversized descriptions to `<= 1024` characters.
- **Cross-model adapters:** Added `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.cursor/rules/daftarche-skills.mdc`, `.github/copilot-instructions.md`, `skills.json`, and automated installers (`scripts/install.ps1`, `scripts/install.sh`).

## Quick Start

```bash
# Install a single skill via npx skills
npx skills add senatorpersian/daftarche-maharatha --skill 2d-essentials

# Or clone and use the interactive installers
git clone https://github.com/senatorpersian/daftarche-maharatha.git
cd daftarche-maharatha

# Windows PowerShell
.\scripts\install.ps1 -List
.\scripts\install.ps1 -Target antigravity -Category gamedev

# macOS / Linux
./scripts/install.sh --list
./scripts/install.sh --target claude --category security

# Validate all 2,074 skills
python scripts/validate_skills.py
```

## Documentation

- [Persian Main Guide (`README.md`)](README.md)
- [Persian Full 2,074-Skill Catalog (`docs/fa/CATALOG.md`)](docs/fa/CATALOG.md)
- [Persian Multi-Model Guide (`docs/fa/MULTI_MODEL_GUIDE.md`)](docs/fa/MULTI_MODEL_GUIDE.md)
- [English Multi-Model Guide (`docs/en/MULTI_MODEL_GUIDE.md`)](docs/en/MULTI_MODEL_GUIDE.md)
- [Agent Skills Standard Guide (`docs/fa/SKILL_STANDARD.md`)](docs/fa/SKILL_STANDARD.md)
