#!/usr/bin/env python3
"""
Builds catalog/skills-index.json, catalog/categories.json, and docs/fa/CATALOG.md
from all validated skills under ./skills/.
"""

import json
import os
import re
from collections import Counter, defaultdict

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT_DIR, "skills")
CATALOG_DIR = os.path.join(ROOT_DIR, "catalog")
FA_CATALOG_PATH = os.path.join(ROOT_DIR, "docs", "fa", "CATALOG.md")

CATEGORIES = [
    {
        "id": "gamedev",
        "emoji": "🎮",
        "fa": "توسعه بازی و موتورهای بازی‌سازی",
        "en": "Game Development & Engines",
        "fa_desc": "مهارت‌های تخصصی Godot 4، Unity، Unreal Engine، شیدرها، فیزیک بازی، شبکه چندنفره، هوش مصنوعی بازی و طراحی مراحل.",
    },
    {
        "id": "cad-3d-bim",
        "emoji": "🧊",
        "fa": "طراحی سه‌بعدی، CAD، معماری و پرینت سه‌بعدی",
        "en": "3D Modeling, CAD, BIM & 3D Printing",
        "fa_desc": "مدل‌سازی پارامتریک و سه‌بعدی با Blender، Build123d، CadQuery، Fusion 360، Bonsai/BIM، طراحی محاسباتی و پرینت سه‌بعدی.",
    },
    {
        "id": "robotics-hardware",
        "emoji": "⚙️",
        "fa": "رباتیک، سخت‌افزار، الکترونیک و PCB",
        "en": "Robotics, Embedded Hardware & PCB",
        "fa_desc": "طراحی مدار و برد PCB/PCBA، میکروکنترلرهای ESP32 و Arduino، سیستم‌عامل ربات (ROS)، فیرمور، شبیه‌سازی مدار و مکاترونیک.",
    },
    {
        "id": "ai-agents",
        "emoji": "🤖",
        "fa": "هوش مصنوعی، ایجنت‌ها، RAG و مهندسی پرامپت",
        "en": "AI Agents, LLMs, RAG & Prompt Engineering",
        "fa_desc": "ساخت ایجنت‌های هوشمند (LangChain، CrewAI، AutoGPT، LlamaIndex)، سرورهای MCP، معماری حافظه، ارزیابی مدل‌ها و مهندسی پرامپت.",
    },
    {
        "id": "security",
        "emoji": "🔐",
        "fa": "امنیت سایبری، تست نفوذ و OWASP",
        "en": "Cybersecurity, Pentesting & Compliance",
        "fa_desc": "تست نفوذ وب و کلود (AWS/AD)، باگ‌بانتی، بررسی آسیب‌پذیری‌های OWASP، رمزنگاری، مقاوم‌سازی انتشار و ممیزی امنیتی.",
    },
    {
        "id": "databases-data",
        "emoji": "🗄️",
        "fa": "پایگاه‌داده، SQL و مهندسی داده",
        "en": "Databases, SQL & Data Engineering",
        "fa_desc": "بهینه‌سازی کوئری‌های SQL، معماری PostgreSQL و PlanetScale، نمایه‌سازی، تراکنش‌ها، داده‌های علمی و تحلیل داده.",
    },
    {
        "id": "web-frontend",
        "emoji": "🌐",
        "fa": "توسعه وب، فرانت‌اند و رابط کاربری",
        "en": "Web Development, Frontend & UI/UX",
        "fa_desc": "ساخت رابط کاربری مدرن با React، Next.js، TypeScript، Tailwind CSS، گرافیک وب Three.js، دسترس‌پذیری و سیستم‌های طراحی.",
    },
    {
        "id": "devops-cloud",
        "emoji": "☁️",
        "fa": "دواپس، کلود، اتوماسیون و گیت‌هاب",
        "en": "DevOps, Cloud, CI/CD & Automation",
        "fa_desc": "استقرار روی Cloudflare و کلود، Docker و Kubernetes، اتوماسیون n8n و Zapier، گیت‌هاب اکشنز و مدیریت زیرساخت.",
    },
    {
        "id": "testing-qa",
        "emoji": "🧪",
        "fa": "تست، تضمین کیفیت (QA) و دیباگ",
        "en": "Testing, QA & Debugging",
        "fa_desc": "تست واحد و سرتاسری (E2E)، Playwright، ممیزی کیفیت کد، تحلیل ریشه‌ای خطاها و خودکارسازی تست نرم‌افزار.",
    },
    {
        "id": "software-eng",
        "emoji": "💻",
        "fa": "مهندسی نرم‌افزار، معماری و الگوهای کدنویسی",
        "en": "Software Engineering & Architecture",
        "fa_desc": "معماری سیستم، طراحی API، بازآرایی کد (Refactoring)، الگوهای طراحی در Python، TypeScript، C#، Rust، Go و مهندسی سیستم.",
    },
    {
        "id": "creative-media",
        "emoji": "🎨",
        "fa": "طراحی، رسانه، اسناد اداری و تولید محتوا",
        "en": "Creative Media, Audio, Video & Documents",
        "fa_desc": "تولید و ویرایش اسناد (PDF، DOCX، XLSX، PPTX)، طراحی بصری، موشن، پیکس‌ل‌آرت، پردازش صدا/MIDI و تایپوگرافی.",
    },
    {
        "id": "science-eng",
        "emoji": "🔬",
        "fa": "علوم، پژوهش دانشگاهی و مهندسی تخصصی",
        "en": "Science, Research & Academic Engineering",
        "fa_desc": "بیوانفورماتیک، فیزیک، شیمی، ریاضیات، مهندسی مکانیک و عمران، نگارش مقالات علمی و تحلیل‌های پژوهشی.",
    },
    {
        "id": "business-growth",
        "emoji": "📊",
        "fa": "کسب‌وکار، محصول، مارکتینگ و سئو",
        "en": "Business, Product, Marketing & SEO",
        "fa_desc": "مدیریت محصول، استراتژی رشد، سئو و بازاریابی، تجارت الکترونیک، مالی، عملیات تیمی و مستندسازی سازمانی.",
    },
    {
        "id": "productivity-tools",
        "emoji": "🧰",
        "fa": "بهره‌وری، ابزارهای CLI و مهارت‌های عمومی",
        "en": "Productivity, CLI Utilities & General",
        "fa_desc": "ابزارهای خط فرمان، مدیریت فایل و سیستم، یادداشت‌برداری، رزومه‌سازی، ترجمه، دستیارهای روزمره و مهارت‌های کاربردی.",
    },
]

RULES = [
    ("gamedev", re.compile(r"\b(godot|unity|unreal|ue5|gdscript|shader|tilemap|parallax|gamedev|game|netcode|procgen|playtest|multiplayer|characterbody|rigidbody|animationtree|2d-essentials|3d-essentials|voxel|sprite|pixel-asset|rpg|platformer|roguelike|fps|inventory-system|dialogue-system|quest-system|ability-system|state-machine|level-design|monetization-patterns)\b", re.I)),
    ("cad-3d-bim", re.compile(r"\b(blender|build123d|b123|cadquery|cad|fusion360|autocad|bonsai|bim|ifc|3d-print|bambu|gcode|mesh|geonodes|sculpt|rigging|rig|retopology|uv-unwrap|gltf|glb|rhino|grasshopper|openscad|freecad|computational-design|cd-|facade|zoning|spatial|3dpc|stl|step-file|parametric)\b", re.I)),
    ("robotics-hardware", re.compile(r"\b(robot|rob-|ros2|urdf|srdf|pcb|pcba|circuit|circ-|esp32|arduino|firmware|actuator|gait|kinematics|embedded|stm32|kicad|tscircuit|jlcpcb|fpga|verilog|sensor|lidar|servo|motor|can-bus|i2c|spi|uart|drone|mechatronics|frc|cscope)\b", re.I)),
    ("security", re.compile(r"\b(security|owasp|pentest|penetration|fuzzing|bug-bounty|xss|csrf|sqli|sql-injection|vulnerability|cve|exploit|active-directory|auth0|oauth|jwt|rbac|encryption|cryptograph|hardening|audit|compliance|sosa|soc2|gdpr|hipaa|red-team|forensic|malware|phishing|zero-trust|secret-scan)\b", re.I)),
    ("ai-agents", re.compile(r"\b(agent|agents|langchain|llamaindex|crewai|autogpt|rag|llm|prompt|mcp|claude|openai|gemini|codex|copilot|antigravity|embedding|vector|fine-tun|eval|evaluation|multimodal|token-efficiency|context-window|ai-sdk|dspy|langgraph|autogen|swarm|skill-creator|writing-skills)\b", re.I)),
    ("databases-data", re.compile(r"\b(sql|postgres|postgresql|mysql|sqlite|planetscale|pscale|redis|mongodb|duckdb|clickhouse|snowflake|bigquery|supabase|prisma|drizzle|orm|database|zarr|parquet|pandas|polars|spark|dbt|airflow|etl|data-pipeline|zinc-database|neo4j|graph-query|migration|schema)\b", re.I)),
    ("web-frontend", re.compile(r"\b(react|nextjs|next-js|vue|svelte|angular|tailwind|css|html|frontend|ui-ux|accessibility|wcag|threejs|three-js|webgl|canvas|svg|animation|framer|shadcn|radix|zustand|redux|tanstack|vite|webpack|browser|dom|responsive|web-design|design-system|figma)\b", re.I)),
    ("devops-cloud", re.compile(r"\b(devops|docker|kubernetes|k8s|terraform|ansible|cloudflare|aws|gcp|azure|vercel|netlify|github|git|ci-cd|workflow|n8n|zapier|make-com|linux|bash|nginx|caddy|prometheus|grafana|observability|telemetry|deploy|serverless|worker)\b", re.I)),
    ("testing-qa", re.compile(r"\b(test|testing|pytest|jest|vitest|playwright|cypress|selenium|qa|e2e|unit-test|integration-test|tdd|bdd|benchmark|load-test|k6|debug|debugging|troubleshoot|profiler|profiling|lint)\b", re.I)),
    ("creative-media", re.compile(r"\b(pdf|docx|xlsx|pptx|word|excel|powerpoint|audio|midi|music|sound|video|ffmpeg|remotion|hyperframes|motion|image|photo|illustration|typography|font|latex|tex|beamer|mermaid|diagram|chart|excalidraw|canva|storyboard|brand|logo|icon)\b", re.I)),
    ("science-eng", re.compile(r"\b(bio|genomic|protein|molecule|chemistry|physics|math|calculus|differential|thermodynamics|fluid|fea|finite-element|mech-engineer|structural|civil|aerospace|quantum|scholar|academic|citation|arxiv|pubmed|clinical|medical|neuro|geospatial|gis|astronomy|statistics|scipy|numpy|matplotlib|pytorch|torch)\b", re.I)),
    ("business-growth", re.compile(r"\b(seo|marketing|growth|product|pricing|monetization|shopify|stripe|payment|agirails|crm|sales|startup|pitch|investor|finance|accounting|legal|contract|hr|recruiting|ab-test|analytics|conversion|funnel|copywriting|brand-strategy|ecommerce|okr|kpi|scrum|agile|jira|linear)\b", re.I)),
    ("software-eng", re.compile(r"\b(api|rest|graphql|grpc|microservice|architecture|refactor|clean-code|design-pattern|typescript|python|rust|golang|go-|csharp|dotnet|java|kotlin|swift|cpp|c\+\+|solid|ddd|cqrs|event-driven|concurrency|async|websocket|sdk|cli|library|package|monorepo|ce-|cc-|eng-|ceng-|senior-)\b", re.I)),
]


def parse_fm_basic(text):
    m = re.match(r"^---\n(.*?)\n---(?:\n|$)(.*)", text.replace("\r\n", "\n"), re.S)
    if not m:
        return {}, text
    fm = m.group(1)
    body = m.group(2)
    fields = {}
    lines = fm.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        km = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if not km:
            i += 1
            continue
        k, rest = km.group(1), km.group(2).strip()
        if rest in (">", "|", ">-", "|-"):
            buf = []
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                if lines[i].strip():
                    buf.append(lines[i].strip())
                i += 1
            fields[k] = " ".join(buf)
        elif rest == "":
            sub = {}
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t", "-")) or not lines[i].strip()):
                sm = re.match(r"^\s+([A-Za-z0-9_-]+)\s*:\s*(.+)$", lines[i])
                if sm:
                    sub[sm.group(1)] = sm.group(2).strip().strip('"\'')
                i += 1
            fields[k] = sub
        else:
            if (rest.startswith('"') and rest.endswith('"')) or (rest.startswith("'") and rest.endswith("'")):
                rest = rest[1:-1]
            fields[k] = rest.replace('\\"', '"')
            i += 1
    return fields, body


def classify_skill(name: str, desc: str) -> str:
    hay = f"{name} {desc}"
    # Strong prefix checks first
    if name.startswith(("godot-", "ue-", "unity-", "unreal-", "game-", "genre-", "2d-", "3d-game")):
        return "gamedev"
    if name.startswith(("b123-", "bonsai-", "cd-", "blender-", "3dpc-", "3d-print")):
        return "cad-3d-bim"
    if name.startswith(("rob-", "circ-", "pcba-", "cscope-")):
        return "robotics-hardware"
    if name.startswith(("sql-", "pscale-")):
        return "databases-data"
    if name.startswith(("agent-", "agents-", "prompt-", "rag-")):
        return "ai-agents"
    for cat_id, pat in RULES:
        if pat.search(hay):
            return cat_id
    return "productivity-tools"


def main():
    os.makedirs(CATALOG_DIR, exist_ok=True)
    os.makedirs(os.path.dirname(FA_CATALOG_PATH), exist_ok=True)

    dirs = sorted(d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d)))
    records = []
    by_cat = defaultdict(list)

    for d in dirs:
        dp = os.path.join(SKILLS_DIR, d)
        sm = os.path.join(dp, "SKILL.md")
        with open(sm, "r", encoding="utf-8", errors="replace") as fh:
            txt = fh.read()
        fields, _ = parse_fm_basic(txt)
        desc = fields.get("description", "")
        if not isinstance(desc, str):
            desc = str(desc)
        cat = classify_skill(d, desc)
        meta = fields.get("metadata") if isinstance(fields.get("metadata"), dict) else {}

        file_count = sum(len(fs) for _, _, fs in os.walk(dp))
        rec = {
            "name": d,
            "category": cat,
            "description": desc,
            "path": f"skills/{d}/SKILL.md",
            "version": fields.get("version") if isinstance(fields.get("version"), str) else None,
            "license": fields.get("license") if isinstance(fields.get("license"), str) else None,
            "recommended_tier": meta.get("recommended-tier") if meta else None,
            "has_scripts": os.path.isdir(os.path.join(dp, "scripts")),
            "has_references": os.path.isdir(os.path.join(dp, "references")) or os.path.isdir(os.path.join(dp, "reference")),
            "has_assets": os.path.isdir(os.path.join(dp, "assets")),
            "files": file_count,
        }
        records.append(rec)
        by_cat[cat].append(rec)

    cat_summary = []
    for c in CATEGORIES:
        cid = c["id"]
        cat_summary.append({
            **c,
            "count": len(by_cat[cid]),
        })

    with open(os.path.join(CATALOG_DIR, "skills-index.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(
            {
                "standard": "agentskills-v1",
                "total_skills": len(records),
                "categories": cat_summary,
                "skills": records,
            },
            fh,
            ensure_ascii=False,
            indent=2,
        )

    with open(os.path.join(CATALOG_DIR, "categories.json"), "w", encoding="utf-8", newline="\n") as fh:
        json.dump(cat_summary, fh, ensure_ascii=False, indent=2)

    # Generate Persian Catalog (docs/fa/CATALOG.md)
    lines = [
        "# 📚 فهرست جامع و دسته‌بندی‌شدهٔ ۲,۰۷۴ مهارت (دفترچهٔ مهارت‌ها)",
        "",
        "> این فهرست به‌صورت خودکار از فایل‌های استانداردشدهٔ `SKILL.md` تولید شده است. تمام مهارت‌ها دارای فرانت‌متر معتبر `agentskills-v1` و سازگار با **همهٔ مدل‌های هوش مصنوعی** (Claude، GPT/Codex، Gemini/Antigravity، Cursor، Copilot، Windsurf، Cline و مدل‌های لوکال) هستند.",
        "",
        f"**تعداد کل مهارت‌ها:** `{len(records)}` مهارت در `{len(CATEGORIES)}` دستهٔ تخصصی",
        "",
        "## 🗂️ فهرست دسته‌بندی‌ها",
        "",
        "| دسته | عنوان فارسی | English Category | تعداد مهارت |",
        "| :---: | :--- | :--- | :---: |",
    ]

    for c in cat_summary:
        anchor = f"{c['id']}"
        lines.append(f"| {c['emoji']} | [{c['fa']}](#{anchor}) | {c['en']} | **{c['count']}** |")

    lines.append("")
    lines.append("---")
    lines.append("")

    for c in cat_summary:
        cid = c["id"]
        items = by_cat[cid]
        lines.append(f"<a id=\"{cid}\"></a>")
        lines.append(f"## {c['emoji']} {c['fa']} ({c['en']}) — {len(items)} مهارت")
        lines.append("")
        lines.append(f"_{c['fa_desc']}_")
        lines.append("")
        lines.append("| نام مهارت (Skill) | توضیح کاربرد | امکانات همراه | سطح مدل |")
        lines.append("| :--- | :--- | :---: | :---: |")
        for r in items:
            short_desc = r["description"].replace("|", "\\|").replace("\n", " ")
            if len(short_desc) > 150:
                short_desc = short_desc[:147].rstrip() + "..."
            badges = []
            if r["has_scripts"]:
                badges.append("📜 اسکریپت")
            if r["has_references"]:
                badges.append("📖 مرجع")
            if r["has_assets"]:
                badges.append("🎨 فایل")
            badge_str = " ".join(badges) if badges else "📄 راهنما"
            tier_map = {"flagship": "پرچمدار", "balanced": "متعادل", "fast": "سریع"}
            tier = tier_map.get(r["recommended_tier"], "همه‌منظوره")
            lines.append(f"| [`{r['name']}`](../../{r['path']}) | {short_desc} | {badge_str} | {tier} |")
        lines.append("")
        lines.append("[⬆️ بازگشت به بالای فهرست](#️-فهرست-دسته‌بندی‌ها)")
        lines.append("")

    with open(FA_CATALOG_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines))

    print("Category distribution:")
    for c in cat_summary:
        print(f"  {c['id']:20s}: {c['count']}")


if __name__ == "__main__":
    main()
