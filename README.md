<div align="center">

# 📚 دفترچهٔ مهارت‌ها (Daftarche-ye Maharatha)

### بزرگ‌ترین مخزن استانداردسازی‌شدهٔ **۲,۰۷۴ مهارت هوشمند (AI Agent Skills)** — سازگار با **تمامی مدل‌ها و دستیارهای هوش مصنوعی**

[![Skills Count](https://img.shields.io/badge/Skills-2%2C074_Verified-00C853?style=for-the-badge&logo=sparkles&logoColor=white)](docs/fa/CATALOG.md)
[![Open Standard](https://img.shields.io/badge/Standard-AgentSkills_v1-2979FF?style=for-the-badge&logo=markdown&logoColor=white)](docs/fa/SKILL_STANDARD.md)
[![Multi-Model](https://img.shields.io/badge/Models-Gemini_4_%7C_Claude_5_%7C_GPT--6_%7C_Grok_4.7_%7C_DeepSeek_V4_%7C_Qwen4-8A63D2?style=for-the-badge)](docs/fa/MULTI_MODEL_GUIDE.md)
[![Validation](https://img.shields.io/badge/QA_Check-0_Errors-00E5FF?style=for-the-badge&logo=checkmarx&logoColor=black)](scripts/validate_skills.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-F59E0B?style=for-the-badge)](LICENSE)

<br/>

**[🇮🇷 راهنمای جامع فارسی](#-معرفی-پروژه)** • **[📚 فهرست ۲,۰۷۴ مهارت](docs/fa/CATALOG.md)** • **[🤖 راهنمای همه مدل‌ها](docs/fa/MULTI_MODEL_GUIDE.md)** • **[📐 استاندارد مهارت‌ها](docs/fa/SKILL_STANDARD.md)** • **[🇬🇧 English README](README.en.md)**

</div>

---

## 🌟 معرفی پروژه

**دفترچهٔ مهارت‌ها** یک کتابخانهٔ جامع، استانداردسازی‌شده و آمادهٔ تولید شامل **۲,۰۷۴ مهارت تخصصی (Agent Skills)** در ۱۴ حوزهٔ مهندسی، طراحی سه‌بعدی، بازی‌سازی، رباتیک، امنیت سایبری، داده، هوش مصنوعی و کسب‌وکار است.

تمامی مهارت‌های این مجموعه بر اساس **استاندارد جهانی [Agent Skills (`agentskills.io`)](docs/fa/SKILL_STANDARD.md)** و روش روز دنیا (**Progressive Disclosure / بارگذاری تدریجی**) بازبینی، اصلاح و برای **تمام مدل‌ها و پلتفرم‌های هوش مصنوعی** تطبیق داده شده‌اند — بدون قفل شدن روی یک مدل یا شرکت خاص!

### ✨ چه اصلاحات و استانداردسازی‌هایی انجام شده است؟

در بازبینی کامل این مجموعه، بیش از **۵۹۹ خطای ساختاری و ناسازگاری بین‌مدلی** شناسایی و به‌صورت کامل برطرف شد تا اعتبارسنجی خودکار روی همهٔ **۲,۰۷۴ مهارت** با **۰ خطا** عبور کند:

| نوع اصلاح | توضیح دقیق فنی | وضعیت |
| :--- | :--- | :---: |
| **رفع قفل اختصاصی مدل (`model:` Lock)** | حذف کلیدهای وابسته به یک برند (مانند `model: sonnet/opus/haiku`) در ۹۳ مهارت و تبدیل آن به راهنمای بی‌طرف `metadata.recommended-tier` (`fast` / `balanced` / `flagship`) | ✅ انجام شد |
| **تکمیل فرانت‌مترهای گمشده** | افزودن YAML Frontmatter معتبر (`name`، `description`، `metadata`) برای ۲۶ مهارتی که فاقد متادیتا بودند و حذف فایل تست خراب (`bad-frontmatter`) | ✅ انجام شد |
| **یکسان‌سازی نام‌ها (`kebab-case`)** | تطبیق ۱۰۰٪ فیلد `name` با نام پوشه در بیش از ۴۰۰ مهارت و استانداردسازی نام پوشه‌ها به حروف کوچک خط‌تیره‌دار | ✅ انجام شد |
| **رفع خطاهای YAML و کاراکتر BOM** | حذف UTF-8 BOM، اصلاح تایپوی `+description:`، نقل‌قول‌گذاری ایمن `:` در توضیحات ۱۷ مهارت و کوتاه‌سازی استاندارد توضیحات بالای ۱۰۲۴ کاراکتر | ✅ انجام شد |
| **آداپتورهای جهانی همه مدل‌ها** | افزودن فایل‌های کشف خودکار `AGENTS.md`، `GEMINI.md`، `CLAUDE.md`، `.cursor/rules/`، `.github/copilot-instructions.md` و `skills.json` | ✅ انجام شد |
| **فهرست ماشینی + کاتالوگ فارسی** | تولید `catalog/skills-index.json`، کاتالوگ کامل فارسی و اسکریپت‌های نصب خودکار برای ویندوز، مک و لینوکس | ✅ انجام شد |

---

## 🤖 جدول سازگاری با تمام مدل‌ها و ابزارهای هوش مصنوعی (به‌روزرسانی ۲۰۲۶)

این مخزن به‌صورت کامل بر پایهٔ استاندارد باز `agentskills.io` و بدون قفل اختصاصی روی یک مدل یا شرکت طراحی شده و با **تمامی مدل‌های مرزی (Frontier)، کدنویسی، استدلالی و متن‌باز روز دنیا** سازگار است:

### ۱. مدل‌های پشتیبانی‌شده (نسل روز دنیا)

| شرکت / خانوادهٔ مدل | جدیدترین مدل‌های پشتیبانی‌شده | سطح پیشنهادی (`recommended-tier`) | نوع دسترسی |
| :--- | :--- | :--- | :---: |
| **Google Gemini** | `Gemini 4 Carbon` · `Gemini 4 Neon` · `Gemini 4 Hydrogen` · `Gemini 3.8 Flash` · `3.5 Flash-Lite` | `flagship` / `balanced` / `fast` | ابری / API |
| **Anthropic Claude** | `Claude Fable 5.2` / `Mythos 5.2` · `Claude Opus 5.5` · `Claude Sonnet 5.5` · `Claude Haiku 5.5` | `flagship` / `balanced` / `fast` | ابری / API |
| **OpenAI (GPT & Codex)** | `GPT-6.2 Astra` · `GPT-6.1 Sol` · `GPT-6.1 Terra` · `GPT-6 Luna` (+ پروفایل‌های Codex) | `flagship` / `balanced` / `fast` | ابری / API |
| **xAI (Grok)** | `Grok 4.7` · `Grok 4.6` · `Grok 4.5` · نسخه‌های `Grok Build / Code` | `flagship` / `balanced` | ابری / API |
| **DeepSeek** | `DeepSeek-V4-Pro` · `DeepSeek-V4.1-Flash` | `flagship` / `balanced` / `fast` | ابری / متن‌باز |
| **Alibaba Qwen** | `Qwen4-Max` · `Qwen3.8 / Qwen4 Open-Weight (2.4T MoE & 27B)` · `Qwen-Flash / Plus` | `flagship` / `balanced` / `fast` | ابری / متن‌باز |
| **Meta (Llama & Muse)** | `Llama 4 Maverick` · `Llama 4 Scout (10M Context)` · `Muse Spark Open` · `Muse Glimmer (30B)` | `flagship` / `balanced` / `fast` | متن‌باز / لوکال |
| **Mistral AI** | `Mistral Large 4` · `Voxtral 3` · `Mistral OCR 4` | `flagship` / `balanced` | ابری / متن‌باز |
| **Zhipu AI (GLM)** | `GLM-5.4` (معماری Loop Transformer) | `flagship` / `balanced` | ابری / API |
| **Moonshot AI (Kimi)** | `Kimi K3.1 Pro` (کانتکست 1M و Kimi Code) | `flagship` / `balanced` | ابری / API |
| **MiniMax** | `MiniMax M3.1 Flash` · سری `MiniMax M3` | `balanced` / `fast` | ابری / متن‌باز |
| **Amazon Bedrock (Nova)** | `Nova 2 Pro` · `Nova 2 Lite` · `Nova 2 Omni` · `Nova 2.5 Sonic` | `flagship` / `balanced` / `fast` | ابری (AWS) |
| **Cohere** | `Command A+` · `North Mini Code (30B MoE)` | `flagship` / `balanced` | سازمانی / لوکال |
| **NVIDIA Nemotron** | `Nemotron 3.5 Super VL (120B)` · `Nemotron 3.5 Bolt` · `Nemotron for Science` | `balanced` / `fast` | سازمانی / لوکال |

### ۲. ابزارها، IDEها و ایجنت‌های کدنویسی سازگار

| ابزار / پلتفرم هوش مصنوعی | مدل‌های قابل استفاده | فایل آداپتور / مسیر نصب | وضعیت |
| :--- | :--- | :--- | :---: |
| **Google Antigravity & Gemini CLI** | `Gemini 4 Carbon / Neon / Hydrogen` · `3.8 Flash` · مدل‌های همکار | `GEMINI.md` + `skills.json` + `~/.gemini/antigravity/skills/` | ✅ کامل |
| **Anthropic Claude Code** | `Claude Fable 5.2` · `Opus 5.5` · `Sonnet 5.5` · `Haiku 5.5` | `CLAUDE.md` + `~/.claude/skills/` | ✅ کامل |
| **OpenAI Codex CLI & ChatGPT** | `GPT-6.2 Astra` · `GPT-6.1 Sol / Terra` · `GPT-6 Luna` | `AGENTS.md` + `~/.agents/skills/` | ✅ کامل |
| **Cursor IDE** | همهٔ مدل‌ها (Claude 5 / GPT-6 / Gemini 4 / Grok 4.7 / DeepSeek V4) | `.cursor/rules/daftarche-skills.mdc` + `.cursor/skills/` | ✅ کامل |
| **AWS Kiro** | `Claude 5` / مدل‌های Spec-Driven در Kiro | `AGENTS.md` + `.agents/skills/` | ✅ کامل |
| **GitHub Copilot** | `GPT-6` / `Claude 5` / `Gemini 4` در VS Code و JetBrains | `.github/copilot-instructions.md` + `.github/skills/` | ✅ کامل |
| **Windsurf / Codeium** | Cascade با پشتیبانی از تمام مدل‌های مرزی و کدنویسی | `~/.codeium/windsurf/skills/` + `AGENTS.md` | ✅ کامل |
| **JetBrains AI & Junie / Zed / Trae / Amp / Aider** | هر مدل API یا لوکال متصل به ابزار | `AGENTS.md` + `catalog/skills-index.json` | ✅ کامل |
| **Cline / Roo Code / OpenCode / Goose** | همهٔ ارائه‌دهندگان (OpenAI، Anthropic، Google، DeepSeek، OpenRouter، لوکال) | `AGENTS.md` + `.agents/skills/` | ✅ کامل |
| **اجرای لوکال (Ollama / LM Studio / vLLM)** | `Qwen3.8/4` · `DeepSeek-V4` · `Llama 4 / Muse Glimmer` · `Nemotron 3.5 Bolt` · `North Mini Code` | راهنمای پرامپت سیستم در `docs/fa/MULTI_MODEL_GUIDE.md` | ✅ کامل |

📖 **برای آموزش گام‌به‌گام نصب، تنظیمات دقیق و جدول تطبیق مدل‌ها در تک‌تک این ابزارها، راهنمای [MULTI_MODEL_GUIDE.md](docs/fa/MULTI_MODEL_GUIDE.md) را بخوانید.**

---

## 🗂️ دسته‌بندی کل ۲,۰۷۴ مهارت

تمام مهارت‌ها در ۱۴ حوزهٔ تخصصی دسته‌بندی شده‌اند. برای جستجو و مشاهدهٔ جدول کامل هر دسته روی نام آن کلیک کنید:

| آیکون | دسته‌بندی فارسی | English Category | تعداد مهارت | لینک مستقیم فهرست |
| :---: | :--- | :--- | :---: | :--- |
| 🎮 | **توسعه بازی و موتورهای بازی‌سازی** | Game Development & Engines | **۴۴۸** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#gamedev) |
| 🧊 | **طراحی سه‌بعدی، CAD، معماری و پرینت سه‌بعدی** | 3D Modeling, CAD, BIM & 3D Printing | **۲۷۷** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#cad-3d-bim) |
| 🧰 | **بهره‌وری، ابزارهای CLI و مهارت‌های عمومی** | Productivity, CLI Utilities & General | **۲۵۹** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#productivity-tools) |
| 🤖 | **هوش مصنوعی، ایجنت‌ها، RAG و مهندسی پرامپت** | AI Agents, LLMs, RAG & Prompt Engineering | **۲۲۸** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#ai-agents) |
| 🗄️ | **پایگاه‌داده، SQL و مهندسی داده** | Databases, SQL & Data Engineering | **۱۹۱** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#databases-data) |
| 🔐 | **امنیت سایبری، تست نفوذ و OWASP** | Cybersecurity, Pentesting & Compliance | **۱۲۸** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#security) |
| 💻 | **مهندسی نرم‌افزار، معماری و الگوهای کدنویسی** | Software Engineering & Architecture | **۱۰۹** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#software-eng) |
| ☁️ | **دواپس، کلود، اتوماسیون و گیت‌هاب** | DevOps, Cloud, CI/CD & Automation | **۹۶** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#devops-cloud) |
| 🌐 | **توسعه وب، فرانت‌اند و رابط کاربری** | Web Development, Frontend & UI/UX | **۷۳** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#web-frontend) |
| ⚙️ | **رباتیک، سخت‌افزار، الکترونیک و PCB** | Robotics, Embedded Hardware & PCB | **۵۹** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#robotics-hardware) |
| 🧪 | **تست، تضمین کیفیت (QA) و دیباگ** | Testing, QA & Debugging | **۵۸** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#testing-qa) |
| 🔬 | **علوم، پژوهش دانشگاهی و مهندسی تخصصی** | Science, Research & Academic Engineering | **۵۳** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#science-eng) |
| 📊 | **کسب‌وکار، محصول، مارکتینگ و سئو** | Business, Product, Marketing & SEO | **۵۰** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#business-growth) |
| 🎨 | **طراحی، رسانه، اسناد اداری و تولید محتوا** | Creative Media, Audio, Video & Documents | **۴۵** | [مشاهده مهارت‌ها](docs/fa/CATALOG.md#creative-media) |

---

## ⚡ نصب سریع (Quick Start)

### روش ۱: نصب مستقیم با ابزار جهانی `npx skills` (توصیه‌شده برای پروژه‌ها)

می‌توانید بدون کلون کردن کل مخزن، فقط مهارت دلخواهتان را نصب کنید:

```bash
# نصب یک مهارت مشخص (مثلاً godot یا react یا security)
npx skills add senatorpersian/daftarche-maharatha --skill 2d-essentials
```

### روش ۲: کلون مخزن و نصب دسته‌ای با اسکریپت اختصاصی

```bash
git clone https://github.com/senatorpersian/daftarche-maharatha.git
cd daftarche-maharatha
```

#### در ویندوز (PowerShell):
```powershell
# مشاهده لیست دسته‌بندی‌ها
.\scripts\install.ps1 -List

# نصب مهارت‌های مشخص برای Antigravity
.\scripts\install.ps1 -Target antigravity -Skill "2d-essentials,zod-validation-expert"

# نصب کل یک دسته (مثلاً بازی‌سازی) برای Claude Code
.\scripts\install.ps1 -Target claude -Category gamedev

# نصب برای OpenAI Codex، Cursor، Copilot، Windsurf یا Workspace
.\scripts\install.ps1 -Target codex -Category ai-agents
.\scripts\install.ps1 -Target cursor -Category web-frontend
```

#### در لینوکس و macOS (Bash):
```bash
chmod +x scripts/install.sh

# مشاهده دسته‌ها
./scripts/install.sh --list

# نصب دستهٔ امنیت سایبری برای Antigravity یا Gemini CLI
./scripts/install.sh --target antigravity --category security

# نصب همهٔ مهارت‌ها در پوشهٔ استاندارد پروژه (.agents/skills)
./scripts/install.sh --target workspace --all
```

---

## 🧠 روش کار مدرن: بارگذاری تدریجی (Progressive Disclosure)

چرا نباید همهٔ ۲,۰۷۴ مهارت را یکجا داخل کانتکست مدل ریخت؟
در معماری روز دنیا (**Progressive Disclosure**):

1. **لایه اول — کشف سریع (Discovery):** مدل هوش مصنوعی فقط `name` و `description` مهارت‌ها (یا `catalog/skills-index.json`) را می‌بیند که مصرف توکن بسیار ناچیزی دارد.
2. **لایه دوم — فعال‌سازی (Activation):** تنها زمانی که درخواست کاربر به یک حوزه مرتبط شد، فایل `skills/<skill-name>/SKILL.md` مربوطه خوانده می‌شود.
3. **لایه سوم — منابع عمیق (On-Demand Resources):** فایل‌های `references/`، قالب‌های `assets/` و اسکریپت‌های `scripts/` فقط در صورت نیاز اجرا یا مطالعه می‌شوند.

> این الگو باعث می‌شود حتی مدل‌های سبک‌تر و لوکال با پنجرهٔ کانتکست محدود، با دقت بسیار بالا و کمترین هزینهٔ توکن عمل کنند.

---

## 🏗️ ساختار مخزن

```text
daftarche-maharatha/
├── README.md                          # صفحهٔ اصلی و راهنمای جامع فارسی
├── README.en.md                       # مستندات کامل انگلیسی
├── AGENTS.md                          # دستورالعمل استاندارد جهانی (Codex، Antigravity، OpenCode و...)
├── GEMINI.md                          # راهنمای Google Gemini CLI و Antigravity
├── CLAUDE.md                          # راهنمای Anthropic Claude Code
├── skills.json                        # مانیفست کشف استاندارد مهارت‌ها
├── .cursor/rules/daftarche-skills.mdc # قوانین کشف مهارت در Cursor IDE
├── .github/copilot-instructions.md    # دستورالعمل GitHub Copilot
├── catalog/
│   ├── skills-index.json              # ایندکس ماشینی کامل ۲,۰۷۴ مهارت
│   └── categories.json                # آمار و ساختار ۱۴ دسته
├── docs/
│   ├── fa/
│   │   ├── CATALOG.md                 # فهرست دسته‌بندی‌شدهٔ کامل ۲,۰۷۴ مهارت به فارسی
│   │   ├── MULTI_MODEL_GUIDE.md       # راهنمای تطبیق و نصب روی همه مدل‌های هوش مصنوعی
│   │   ├── SKILL_STANDARD.md          # آموزش استاندارد روز دنیا (agentskills.io)
│   │   └── CONTRIBUTION_AND_QA.md     # راهنمای مشارکت و تست خودکار
│   └── en/
│       └── MULTI_MODEL_GUIDE.md       # English Multi-Model Integration Guide
├── scripts/
│   ├── validate_skills.py             # اعتبارسنج خودکار استاندارد برای همهٔ مهارت‌ها
│   ├── build_catalog.py               # تولیدکنندهٔ خودکار کاتالوگ و ایندکس JSON
│   ├── install.ps1                    # نصب‌کنندهٔ هوشمند ویندوز (PowerShell)
│   └── install.sh                     # نصب‌کنندهٔ هوشمند مک و لینوکس (Bash)
└── skills/                            # ۲,۰۷۴ مهارت استانداردسازی‌شده و آمادهٔ اجرا
```

---

## 🔍 اعتبارسنجی و تضمین کیفیت (QA)

پس از هرگونه ویرایش یا افزودن مهارت جدید، اسکریپت اعتبارسنجی را اجرا کنید:

```bash
python scripts/validate_skills.py
```

خروجی فعلی روی کل مخزن:
```text
Checked 2074 skills.
Errors: 0 | Warnings: 0
```

---

## 📄 مجوز (License)

ابزارها، مستندات و اسکریپت‌های این مخزن تحت مجوز **MIT** منتشر شده‌اند ([LICENSE](LICENSE)). مهارت‌هایی که در پوشهٔ اختصاصی خود دارای فایل `LICENSE` یا `LICENSE.txt` هستند، تابع مجوز اصلی نویسندهٔ خود باقی می‌مانند.

<div align="center">

ساخته‌شده با ❤️ برای جامعهٔ فارسی‌زبان و توسعه‌دهندگان هوش مصنوعی

</div>
