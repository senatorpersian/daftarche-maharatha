# 🤖 راهنمای جامع استفاده در تمام مدل‌ها و ابزارهای هوش مصنوعی

این راهنما نحوهٔ نصب، پیکربندی و استفادهٔ بهینه از **۲,۰۷۴ مهارت دفترچهٔ مهارت‌ها** را در **تمام مدل‌ها، محیط‌های برنامه‌نویسی (IDE) و چت‌بات‌های هوش مصنوعی** توضیح می‌دهد.

---

## ۱. Google Antigravity و Gemini CLI

**Antigravity** و **Gemini CLI** به‌صورت بومی از استاندارد `SKILL.md` و فایل‌های `GEMINI.md` / `AGENTS.md` / `skills.json` پشتیبانی می‌کنند.

### نصب سراسری (Global) برای همهٔ پروژه‌ها:
```powershell
# ویندوز (PowerShell)
.\scripts\install.ps1 -Target antigravity -Category ai-agents
# یا برای Gemini CLI:
.\scripts\install.ps1 -Target gemini -Category gamedev
```

```bash
# مک و لینوکس
./scripts/install.sh --target antigravity --category ai-agents
```

### نصب فقط در یک پروژه (Workspace):
```powershell
.\scripts\install.ps1 -Target workspace -Skill "react-best-practices,zod-validation-expert"
```
مهارت‌ها در مسیر `.agents/skills/` پروژه قرار می‌گیرند و مدل‌های **Gemini** به‌صورت خودکار با الگوی بارگذاری تدریجی آن‌ها را کشف می‌کنند.

---

## ۲. Anthropic Claude Code و Claude Desktop / Projects

### در Claude Code (ترمینال):
```bash
# نصب یک دسته در مسیر استاندارد کلود (~/.claude/skills)
./scripts/install.sh --target claude --category security
```
در ویندوز:
```powershell
.\scripts\install.ps1 -Target claude -Category security
```
**نکتهٔ مهم:** در نسخهٔ استانداردسازی‌شدهٔ ما، کلیدهای قفل‌کنندهٔ `model: sonnet/opus/haiku` به `metadata.recommended-tier` منتقل شده‌اند؛ بنابراین مهارت‌ها هم با مدل‌های Claude و هم با مدل‌های دیگر بدون خطا اجرا می‌شوند.

### در Claude.ai (نسخهٔ وب / Projects):
1. یک Project جدید بسازید.
2. فایل `SKILL.md` مهارت مورد نظرتان (و در صورت نیاز فایل‌های پوشهٔ `references/` آن) را در بخش **Project Knowledge** آپلود کنید.
3. در دستور پروژه بنویسید: «به زبان فارسی پاسخ بده و دقیقاً طبق دستورالعمل `SKILL.md` عمل کن.»

---

## ۳. OpenAI Codex CLI و ChatGPT (خانوادهٔ GPT-6)

### در OpenAI Codex CLI:
Codex CLI به‌طور کامل از فایل `AGENTS.md` و استاندارد `.agents/skills/` پشتیبانی می‌کند و با مدل‌های **`GPT-6.2 Astra`**، **`GPT-6.1 Sol`**، **`GPT-6.1 Terra`** و **`GPT-6 Luna`** به‌صورت بومی کار می‌کند:
```powershell
.\scripts\install.ps1 -Target codex -Category software-eng
```
یا مستقیم از طریق `npx skills`:
```bash
npx skills add senatorpersian/daftarche-maharatha --skill api-integration-specialist
```

### در ChatGPT (نسخهٔ وب / Custom GPT):
1. فایل `SKILL.md` مهارت انتخابی را دانلود یا باز کنید.
2. متن آن را در بخش **Instructions** یک Custom GPT قرار دهید (یا فایل را مستقیم در چت ضمیمه کنید).
3. برای مهارت‌هایی که پوشهٔ `references/` دارند، فایل‌های مرجع را در بخش **Knowledge** آپلود کنید.

---

## ۴. Cursor IDE و AWS Kiro

- **Cursor IDE:** فایل `.cursor/rules/daftarche-skills.mdc` از قبل در این مخزن آماده شده است. برای نصب مهارت‌ها در پروژهٔ خودتان:
  ```powershell
  .\scripts\install.ps1 -Target cursor -Category web-frontend
  ```
  این دستور مهارت‌ها را در `.cursor/skills/` قرار می‌دهد تا با تمام مدل‌های فعال در Cursor (`Claude 5.5`، `GPT-6.1/6.2`، `Gemini 4`، `Grok 4.7`، `DeepSeek-V4`) اجرا شوند.
- **AWS Kiro:** با اجرای دستور زیر با `-Target workspace`، مهارت‌ها در `.agents/skills/` قرار می‌گیرند و کنار `AGENTS.md` در جریان کار Spec-Driven (`requirements.md` / `design.md` / `tasks.md`) قابل فراخوانی هستند.

---

## ۵. GitHub Copilot (VS Code / JetBrains)

مخزن دارای فایل رسمی `.github/copilot-instructions.md` است. برای نصب مهارت‌های منتخب در پروژهٔ خودتان:
```powershell
.\scripts\install.ps1 -Target copilot -Skill "playwright-skill,typescript-expert"
```

---

## ۶. Windsurf، JetBrains Junie، Zed، Trae، Amp، Aider، Cline، Roo Code، OpenCode و Goose

- **Windsurf:**
  ```powershell
  .\scripts\install.ps1 -Target windsurf -Category devops-cloud
  ```
- **OpenCode:**
  ```powershell
  .\scripts\install.ps1 -Target opencode -Category databases-data
  ```
- **JetBrains AI & Junie / Zed / Trae / Amp / Aider / Cline / Roo Code / Goose:**
  فایل `AGENTS.md` را در ریشهٔ پروژه قرار دهید و مهارت‌های مورد نیاز را با `-Target workspace` در `.agents/skills/` نصب کنید تا با هر ارائه‌دهندهٔ مدل (OpenAI، Anthropic، Google، xAI، DeepSeek، Qwen، GLM، Kimi، MiniMax، OpenRouter یا لوکال) کار کنند.

---

## ۷. مدل‌های لوکال و متن‌باز (Ollama / LM Studio / vLLM / OpenWebUI)

مدل‌های متن‌باز جدید مانند **`Qwen3.8 / Qwen4`**، **`DeepSeek-V4`**، **`Llama 4 Maverick / Scout`**، **`Muse Glimmer (30B)`**، **`Mistral Large 4`**، **`Nemotron 3.5 Bolt`** و **`North Mini Code`** کیفیت بسیار بالایی دارند، اما در سخت‌افزارهای شخصی بهتر است مدیریت کانتکست رعایت شود:

1. **هرگز چند مهارت غیرمرتبط را هم‌زمان در System Prompt نگذارید.**
2. فقط محتوای `SKILL.md` مهارت مرتبط (بدون بخش‌های اضافی) را به عنوان `System Prompt` وارد کنید.
3. اگر مهارت از دستورهای ابزارمحور (مثل MCP یا `Bash`) نام برده و محیط لوکال شما آن را ندارد، در پایان System Prompt اضافه کنید:
   > «در صورت نبود ابزار مستقیم اجرا، کد و دستورات کامل قابل اجرا را به‌صورت مرحله‌به‌مرحله ارائه بده.»
4. اگر از مدل‌های سبک یا ردهٔ سریع (`fast`) استفاده می‌کنید، سراغ مهارت‌های سبک‌تر بروید و برای مهارت‌های معماری/تحلیلی (`recommended-tier: flagship`) از مدل‌های قدرتمندتر (`DeepSeek-V4-Pro`، `Qwen4`، `Muse Spark Open` یا مدل‌های مرزی ابری) بهره بگیرید.

---

## ۸. تطبیق رده‌های مدل (`recommended-tier`) با مدل‌های روز دنیا

در فایل‌های استانداردشدهٔ این مخزن، به جای قفل کردن نام یک مدل خاص، راهنمای ردهٔ توانمندی درج شده است:

| رده (`recommended-tier`) | Google Gemini | Anthropic Claude | OpenAI | xAI / DeepSeek / Qwen / GLM / Kimi | مدل‌های لوکال و لبه‌ای |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`fast`** | `Gemini 3.8 Flash` · `3.5 Flash-Lite` | `Claude Haiku 5.5` | `GPT-6 Luna` · `GPT-6.1 Terra` | `DeepSeek-V4.1-Flash` · `Qwen-Flash` · `MiniMax M3.1 Flash` | `Nemotron 3.5 Bolt E4B` · `Qwen3.8` سبک |
| **`balanced`** | `Gemini 4 Hydrogen` · `Gemini 4 Neon` | `Claude Sonnet 5.5` | `GPT-6.1 Sol` | `Grok 4.6 / Build` · `Qwen-Plus` · `Amazon Nova 2 Lite/Pro` | `Muse Glimmer (30B)` · `North Mini Code (30B)` · `Llama 4 Scout` |
| **`flagship`** | `Gemini 4 Carbon` · `Gemini 4 Neon` | `Claude Fable/Mythos 5.2` · `Opus 5.5` | `GPT-6.2 Astra` | `Grok 4.7` · `DeepSeek-V4-Pro` · `Qwen4-Max` · `GLM-5.4` · `Kimi K3.1 Pro` · `Mistral Large 4` | `Qwen3.8-2.4T MoE` · `Muse Spark Open` · `Llama 4 Maverick` |
