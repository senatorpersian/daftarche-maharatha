<div align="center">

# 📚 Daftarche-ye Maharatha (دفترچهٔ مهارت‌ها)

### **2,074 Standardized, Model-Agnostic AI Agent Skills** — Built on the Open `agentskills.io` Standard

[![Skills Count](https://img.shields.io/badge/Skills-2%2C074_Verified-00C853?style=for-the-badge)](docs/fa/CATALOG.md)
[![Standard](https://img.shields.io/badge/Standard-AgentSkills_v1-2979FF?style=for-the-badge)](docs/fa/SKILL_STANDARD.md)
[![Compatibility](https://img.shields.io/badge/Models-Gemini_4_%7C_Claude_5_%7C_GPT--6_%7C_Grok_4.7_%7C_DeepSeek_V4_%7C_Qwen4-8A63D2?style=for-the-badge)](docs/en/MULTI_MODEL_GUIDE.md)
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

## Supported Models & AI Runtimes (Late 2026)

Every skill is model-agnostic (`agentskills-v1`) and verified to work across all modern frontier, coding, reasoning, and open-weight model families:

* **Google Gemini:** `Gemini 4 Carbon`, `Gemini 4 Neon`, `Gemini 4 Hydrogen`, `Gemini 3.8 Flash`, `Gemini 3.5 Flash-Lite`
* **Anthropic Claude:** `Claude Fable 5.2` / `Mythos 5.2`, `Claude Opus 5.5`, `Claude Sonnet 5.5`, `Claude Haiku 5.5`
* **OpenAI (GPT & Codex):** `GPT-6.2 Astra`, `GPT-6.1 Sol`, `GPT-6.1 Terra`, `GPT-6 Luna`
* **xAI:** `Grok 4.7`, `Grok 4.6`, `Grok 4.5` (and Grok Build / Code variants)
* **DeepSeek:** `DeepSeek-V4-Pro`, `DeepSeek-V4.1-Flash`
* **Alibaba Qwen:** `Qwen4-Max`, `Qwen3.8 / Qwen4` Open-Weight (`2.4T MoE` & `27B`), `Qwen-Flash / Plus`
* **Meta:** `Llama 4 Maverick`, `Llama 4 Scout`, `Muse Spark Open`, `Muse Glimmer (30B)`
* **Mistral AI:** `Mistral Large 4`, `Voxtral 3`, `Mistral OCR 4`
* **Zhipu / Moonshot / MiniMax:** `GLM-5.4`, `Kimi K3.1 Pro`, `MiniMax M3.1 Flash` & `M3`
* **Enterprise & Edge:** Amazon `Nova 2 Pro / Lite / Omni / 2.5 Sonic`, Cohere `Command A+` & `North Mini Code`, NVIDIA `Nemotron 3.5 Super VL / Bolt`

**Supported IDEs & CLI Agents:** Google Antigravity, Gemini CLI, Claude Code, OpenAI Codex CLI, Cursor, AWS Kiro, GitHub Copilot, Windsurf, JetBrains Junie, Zed, Trae, Amp, Aider, Cline, Roo Code, OpenCode, Goose, Ollama, LM Studio, and vLLM.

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
