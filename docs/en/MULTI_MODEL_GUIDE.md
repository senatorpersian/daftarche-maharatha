# 🤖 Multi-Model Integration Guide

**Daftarche-ye Maharatha** is engineered to run seamlessly across **every major AI coding agent, IDE, and LLM runtime**.

## Compatibility Matrix

| Runtime / IDE / CLI | Supported Models | Discovery Mechanism | Install Command |
| :--- | :--- | :--- | :--- |
| **Google Antigravity & Gemini CLI** | `Gemini 4 Carbon / Neon / Hydrogen`, `3.8 Flash`, `3.5 Flash-Lite` | `GEMINI.md` + `skills.json` | `.\scripts\install.ps1 -Target antigravity -Category <id>` |
| **Anthropic Claude Code** | `Claude Fable/Mythos 5.2`, `Opus 5.5`, `Sonnet 5.5`, `Haiku 5.5` | `CLAUDE.md` + `~/.claude/skills/` | `./scripts/install.sh --target claude --category <id>` |
| **OpenAI Codex CLI** | `GPT-6.2 Astra`, `GPT-6.1 Sol / Terra`, `GPT-6 Luna` | `AGENTS.md` + `~/.agents/skills/` | `./scripts/install.sh --target codex --category <id>` |
| **Cursor IDE** | All frontier & coding models (`Claude 5.5`, `GPT-6`, `Gemini 4`, `Grok 4.7`, `DeepSeek-V4`) | `.cursor/rules/daftarche-skills.mdc` | `./scripts/install.sh --target cursor --category <id>` |
| **GitHub Copilot** | `GPT-6`, `Claude 5`, `Gemini 4` | `.github/copilot-instructions.md` | `./scripts/install.sh --target copilot --category <id>` |
| **Windsurf** | Cascade + Frontier Models | `~/.codeium/windsurf/skills/` | `./scripts/install.sh --target windsurf --category <id>` |
| **AWS Kiro / JetBrains Junie / Zed / Trae / Amp / Aider / Cline / Roo Code / OpenCode / Goose** | Any cloud API or local provider (`Grok 4.7`, `Qwen4`, `GLM-5.4`, `Kimi K3.1`, `MiniMax M3.1`, `Nova 2`, `Command A+`) | `AGENTS.md` + `.agents/skills/` | `./scripts/install.sh --target workspace --category <id>` |
| **ChatGPT / Claude Web / Gemini Gems** | Web UI models | Upload `SKILL.md` + `references/` | Copy from `skills/<name>/SKILL.md` |
| **Ollama / LM Studio / vLLM** | `Qwen3.8/4`, `DeepSeek-V4`, `Llama 4 / Muse Glimmer`, `Mistral Large 4`, `Nemotron 3.5 Bolt`, `North Mini Code` | Inject single active `SKILL.md` as System Prompt | Use `catalog/skills-index.json` |

## Capability Tiers (`metadata.recommended-tier`)

Vendor-specific top-level `model:` locks (`sonnet`, `opus`, `haiku`) were normalized into portable capability tiers inside `metadata`:

- `fast`: Low-latency / high-throughput tasks (`Gemini 3.8 Flash`, `Gemini 3.5 Flash-Lite`, `Claude Haiku 5.5`, `GPT-6 Luna`, `DeepSeek-V4.1-Flash`, `MiniMax M3.1 Flash`, `Nemotron 3.5 Bolt`)
- `balanced`: Everyday coding & agentic engineering (`Gemini 4 Hydrogen`, `Gemini 4 Neon`, `Claude Sonnet 5.5`, `GPT-6.1 Sol`, `Grok 4.6`, `Nova 2 Pro`, `Muse Glimmer 30B`, `North Mini Code 30B`)
- `flagship`: Deep architecture, security audits & long-horizon reasoning (`Gemini 4 Carbon`, `Claude Fable/Mythos 5.2`, `Claude Opus 5.5`, `GPT-6.2 Astra`, `Grok 4.7`, `DeepSeek-V4-Pro`, `Qwen4-Max`, `Mistral Large 4`, `GLM-5.4`, `Kimi K3.1 Pro`, `Command A+`)
