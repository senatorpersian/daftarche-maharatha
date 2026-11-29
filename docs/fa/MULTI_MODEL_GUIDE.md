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

## ۳. OpenAI Codex CLI و ChatGPT (GPT-4o / o3 / GPT-5)

### در OpenAI Codex CLI:
Codex CLI به‌طور کامل از فایل `AGENTS.md` و استاندارد `.agents/skills/` پشتیبانی می‌کند:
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

## ۴. Cursor IDE

فایل `.cursor/rules/daftarche-skills.mdc` از قبل در این مخزن آماده شده است. اگر می‌خواهید مهارت‌ها را به پروژهٔ خودتان اضافه کنید:
```powershell
.\scripts\install.ps1 -Target cursor -Category web-frontend
```
این دستور مهارت‌ها را در `.cursor/skills/` پروژهٔ شما قرار می‌دهد تا هر مدلی که در Cursor انتخاب کرده‌اید (Claude، GPT، Gemini، DeepSeek و...) بتواند از آن‌ها استفاده کند.

---

## ۵. GitHub Copilot (VS Code / JetBrains)

مخزن دارای فایل رسمی `.github/copilot-instructions.md` است. برای نصب مهارت‌های منتخب در پروژهٔ خودتان:
```powershell
.\scripts\install.ps1 -Target copilot -Skill "playwright-skill,typescript-expert"
```

---

## ۶. Windsurf، Cline، Roo Code، OpenCode و Goose

- **Windsurf:**
  ```powershell
  .\scripts\install.ps1 -Target windsurf -Category devops-cloud
  ```
- **OpenCode:**
  ```powershell
  .\scripts\install.ps1 -Target opencode -Category databases-data
  ```
- **Cline / Roo Code / Goose:**
  فایل `AGENTS.md` را در ریشهٔ پروژه کپی کنید و مهارت‌های مورد نیاز را با `-Target workspace` در `.agents/skills/` قرار دهید.

---

## ۷. مدل‌های لوکال و متن‌باز (Ollama / LM Studio / OpenWebUI / vLLM)

مدل‌های لوکال مانند **Qwen 2.5 / Qwen 3 Coder**، **DeepSeek R1 / V3**، **Llama 3.3 / 4** و **Mistral** معمولاً پنجرهٔ کانتکست کوچک‌تری دارند؛ به همین دلیل این نکات را رعایت کنید:

1. **هرگز چند مهارت غیرمرتبط را هم‌زمان در System Prompt نگذارید.**
2. فقط محتوای `SKILL.md` مهارت مرتبط (بدون بخش‌های اضافی) را به عنوان `System Prompt` وارد کنید.
3. اگر مهارت از دستورهای ابزار محور (مثل MCP یا `Bash`) نام برده و ابزار لوکال شما آن را ندارد، در پایان System Prompt اضافه کنید:
   > «در صورت نبود ابزار مستقیم اجرا، کد و دستورات کامل قابل اجرا را به‌صورت مرحله‌به‌مرحله ارائه بده.»
4. اگر مدل شما در سطح `fast` یا `balanced` است، از مهارت‌های سبک‌تر استفاده کنید و برای مهارت‌های پیچیده (`recommended-tier: flagship`) از مدل‌های قدرتمندتر (مثل Qwen-72B / DeepSeek-R1 / مدل‌های ابری) بهره بگیرید.

---

## ۸. تطبیق رده‌های مدل (`recommended-tier`)

در فایل‌های استانداردشدهٔ این مخزن، به جای قفل کردن نام یک مدل خاص، راهنمای ردهٔ توانمندی درج شده است:

| مقدار `recommended-tier` | معادل پیشنهادی در Gemini / Antigravity | معادل پیشنهادی در OpenAI | معادل پیشنهادی در Claude | معادل پیشنهادی در مدل‌های لوکال |
| :--- | :--- | :--- | :--- | :--- |
| **`fast`** | Gemini Flash / Flash-Lite | GPT-4o-mini / o4-mini | Claude Haiku | Qwen 7B–14B / Llama 8B |
| **`balanced`** | Gemini Pro / Flash | GPT-4o / GPT-5 | Claude Sonnet | Qwen 32B / DeepSeek V3 |
| **`flagship`** | Gemini Pro (High Reasoning) | o3 / GPT-5 Thinking | Claude Opus | DeepSeek R1 / Qwen 72B+ |
