#!/usr/bin/env python3
"""
Universal Agent Skills Validator (agentskills.io + Multi-Model Standard)
Checks all skills under ./skills/ for cross-model compatibility across:
Antigravity / Gemini CLI, Claude Code, OpenAI Codex, Cursor, Windsurf,
GitHub Copilot, Cline, Roo Code, OpenCode, and Goose.
"""

import os
import re
import sys

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(ROOT_DIR, "skills")
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
VENDOR_MODEL_LOCK_RE = re.compile(r"^(sonnet|opus|haiku|claude-|gpt-|gemini-)", re.I)


def extract_frontmatter(raw_bytes):
    if raw_bytes.startswith(b"\xef\xbb\xbf"):
        return None, None, "UTF-8 BOM present at start of file"
    text = raw_bytes.decode("utf-8", errors="replace")
    m = re.match(r"^---\n(.*?)\n---(?:\n|$)(.*)", text.replace("\r\n", "\n"), re.S)
    if not m:
        return None, None, "Missing or malformed YAML frontmatter delimiters (---)"
    return m.group(1), m.group(2), None


def parse_top_level_fields(fm_text):
    """Parse top-level YAML keys and values without requiring external PyYAML."""
    fields = {}
    lines = fm_text.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip() or line.lstrip().startswith("#"):
            i += 1
            continue
        m = re.match(r"^([A-Za-z0-9_-]+)\s*:\s*(.*)$", line)
        if not m:
            i += 1
            continue
        key = m.group(1)
        rest = m.group(2).strip()
        if rest in (">", "|", ">-", "|-"):
            block_lines = []
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                if lines[i].strip():
                    block_lines.append(lines[i].strip())
                i += 1
            fields[key] = " ".join(block_lines)
            continue
        elif rest == "":
            sub_lines = []
            i += 1
            while i < len(lines) and (lines[i].startswith((" ", "\t", "-")) or not lines[i].strip()):
                if lines[i].strip():
                    sub_lines.append(lines[i])
                i += 1
            fields[key] = "\n".join(sub_lines)
            continue
        else:
            # Strip matching outer quotes if present
            if (rest.startswith('"') and rest.endswith('"') and len(rest) >= 2) or (
                rest.startswith("'") and rest.endswith("'") and len(rest) >= 2
            ):
                fields[key] = rest[1:-1]
                fields[f"__quoted_{key}"] = True
            else:
                fields[key] = rest
                fields[f"__quoted_{key}"] = False
            i += 1
    return fields


def validate_all():
    if not os.path.isdir(SKILLS_DIR):
        print(f"ERROR: skills directory not found: {SKILLS_DIR}")
        return 1

    dirs = sorted(d for d in os.listdir(SKILLS_DIR) if os.path.isdir(os.path.join(SKILLS_DIR, d)))
    errors = []
    warnings = []

    for d in dirs:
        if not NAME_RE.match(d):
            errors.append((d, f"Directory name '{d}' is not strict lowercase kebab-case"))
        if len(d) > 64:
            errors.append((d, f"Directory name '{d}' exceeds 64 characters"))

        skill_md = os.path.join(SKILLS_DIR, d, "SKILL.md")
        if not os.path.isfile(skill_md):
            errors.append((d, "Missing SKILL.md"))
            continue

        with open(skill_md, "rb") as fh:
            raw = fh.read()

        fm_text, body, fm_err = extract_frontmatter(raw)
        if fm_err:
            errors.append((d, fm_err))
            continue

        fields = parse_top_level_fields(fm_text)
        name = fields.get("name", "").strip()
        desc = fields.get("description", "").strip()

        if not name:
            errors.append((d, "Missing required 'name' field"))
        elif name != d:
            errors.append((d, f"Frontmatter name '{name}' does not match folder '{d}'"))

        if not desc:
            errors.append((d, "Missing required 'description' field"))
        else:
            if len(desc) > 1024:
                errors.append((d, f"Description exceeds 1024 chars ({len(desc)})"))
            if not fields.get("__quoted_description", True) and ": " in desc:
                errors.append((d, "Unquoted ': ' in single-line description breaks strict YAML parsers"))

        if "model" in fields and VENDOR_MODEL_LOCK_RE.match(fields["model"].strip()):
            errors.append((d, f"Vendor-locked top-level 'model: {fields['model']}' prevents cross-model portability"))

        if not body.strip():
            warnings.append((d, "Empty markdown body"))

    print(f"Checked {len(dirs)} skills.")
    print(f"Errors: {len(errors)} | Warnings: {len(warnings)}")
    for d, msg in errors[:40]:
        print(f"  [ERROR] {d}: {msg}")
    if len(errors) > 40:
        print(f"  ... and {len(errors) - 40} more errors.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(validate_all())
