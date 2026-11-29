# 🤖 Multi-Model Integration Guide

**Daftarche-ye Maharatha** is engineered to run seamlessly across **every major AI coding agent, IDE, and LLM runtime**.

## Compatibility Matrix

| Runtime / Model | Discovery Mechanism | Install Command |
| :--- | :--- | :--- |
| **Google Antigravity** | `GEMINI.md` + `skills.json` + `~/.gemini/antigravity/skills/` | `.\scripts\install.ps1 -Target antigravity -Category <id>` |
| **Gemini CLI** | `GEMINI.md` + `~/.gemini/skills/` | `./scripts/install.sh --target gemini --category <id>` |
| **Anthropic Claude Code** | `CLAUDE.md` + `~/.claude/skills/` | `./scripts/install.sh --target claude --category <id>` |
| **OpenAI Codex CLI** | `AGENTS.md` + `~/.agents/skills/` | `./scripts/install.sh --target codex --category <id>` |
| **Cursor IDE** | `.cursor/rules/daftarche-skills.mdc` + `.cursor/skills/` | `./scripts/install.sh --target cursor --category <id>` |
| **GitHub Copilot** | `.github/copilot-instructions.md` + `.github/skills/` | `./scripts/install.sh --target copilot --category <id>` |
| **Windsurf** | `~/.codeium/windsurf/skills/` | `./scripts/install.sh --target windsurf --category <id>` |
| **OpenCode / Goose / Cline** | `AGENTS.md` + `.agents/skills/` | `./scripts/install.sh --target workspace --category <id>` |
| **ChatGPT / Claude Web / Gems** | Upload `SKILL.md` + `references/` to Project/GPT/Gem | Copy from `skills/<name>/SKILL.md` |
| **Ollama / LM Studio / vLLM** | Inject single active `SKILL.md` as System Prompt | Use `catalog/skills-index.json` to select one skill |

## Capability Tiers (`metadata.recommended-tier`)

Vendor-specific top-level `model:` locks (`sonnet`, `opus`, `haiku`) were normalized into portable capability tiers inside `metadata`:

- `fast`: Lightweight / low-latency tasks (e.g., Gemini Flash-Lite, GPT-4o-mini, Claude Haiku, 7B–14B local models)
- `balanced`: Everyday coding & engineering (e.g., Gemini Pro/Flash, GPT-4o/GPT-5, Claude Sonnet, 32B/MoE local models)
- `flagship`: Deep architecture, security audits & complex synthesis (e.g., Gemini Pro High Reasoning, o3, Claude Opus, DeepSeek R1)
