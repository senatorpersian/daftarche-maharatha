# AGENTS.md — Universal Multi-Model Skills Discovery Guide

This repository (**دفترچهٔ مهارت‌ها / Daftarche-ye Maharatha**) contains **2,074 standardized AI agent skills** following the open **Agent Skills (`agentskills.io`)** specification.

## How Any AI Model or Agent Should Use This Repository

1. **Progressive Disclosure (Never load all skills at once):**
   - Search `catalog/skills-index.json` (by `name`, `category`, or `description`) or browse `docs/fa/CATALOG.md` to find relevant skills for the user's task.
   - Read only the matching `skills/<skill-name>/SKILL.md` file(s) needed for the active task.
   - Load `skills/<skill-name>/references/` or run `skills/<skill-name>/scripts/` only when referenced by the skill instructions.

2. **Model-Agnostic Execution:**
   - Top-level `model:` locks have been removed across all skills for universal compatibility across **Gemini 4 / 3.8**, **Claude 5.5 / Fable 5.2**, **GPT-6.2 / 6.1 / 6**, **Grok 4.7**, **DeepSeek-V4**, **Qwen4 / Qwen3.8**, **Llama 4 / Muse**, **Mistral Large 4**, **GLM-5.4**, **Kimi K3.1**, **MiniMax M3.1**, **Amazon Nova 2**, **Cohere Command A+**, **NVIDIA Nemotron 3.5**, and local Ollama/LM Studio/vLLM runtimes.
   - If `metadata.recommended-tier` is present (`fast`, `balanced`, `flagship`), treat it as a capability hint for choosing an equivalent model on your platform.
   - If a skill mentions platform-specific paths (e.g., `~/.claude/` or `$ARGUMENTS`) or optional MCP tool names, adapt them natively to your current agent runtime and available tools.

3. **Persian User Support (پشتیبانی از کاربران فارسی‌زبان):**
   - Full Persian documentation lives in `README.md` and `docs/fa/`.
   - When the user prompts in Persian, respond in clear, natural Persian while keeping exact code identifiers, CLI commands, and technical terms accurate.

4. **Validation:**
   - After adding or editing any skill, run:
     ```bash
     python scripts/validate_skills.py
     ```
