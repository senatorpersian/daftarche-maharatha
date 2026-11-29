#!/usr/bin/env bash
# Universal Agent Skills Installer for macOS / Linux (Daftarche-ye Maharatha)
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_SRC="$REPO_ROOT/skills"
CATALOG_JSON="$REPO_ROOT/catalog/skills-index.json"
CATEGORIES_JSON="$REPO_ROOT/catalog/categories.json"

TARGET="antigravity"
SKILL=""
CATEGORY=""
INSTALL_ALL=0
LIST_ONLY=0
FORCE=0

usage() {
  cat <<'EOF'
Usage: ./scripts/install.sh [options]

Options:
  --target <name>     antigravity | gemini | claude | codex | cursor | copilot | windsurf | opencode | workspace
  --skill <names>     Comma-separated skill names (e.g. "2d-essentials,zod-validation-expert")
  --category <id>     Install all skills in a category (see --list)
  --all               Install all 2,074 skills
  --list              List available categories and counts
  --force             Overwrite existing installed skills
  -h, --help          Show this help
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target) TARGET="$2"; shift 2 ;;
    --skill) SKILL="$2"; shift 2 ;;
    --category) CATEGORY="$2"; shift 2 ;;
    --all) INSTALL_ALL=1; shift ;;
    --list) LIST_ONLY=1; shift ;;
    --force) FORCE=1; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Unknown option: $1" >&2; usage; exit 1 ;;
  esac
done

if [[ "$LIST_ONLY" -eq 1 ]]; then
  python3 - "$CATEGORIES_JSON" <<'PY'
import json, sys
cats = json.load(open(sys.argv[1], encoding="utf-8"))
print("\n=== Daftarche-ye Maharatha Categories ===")
for c in cats:
    print(f"{c['id']:20s} {c['count']:4d} skills | {c['en']}")
PY
  exit 0
fi

case "$TARGET" in
  antigravity) DEST_ROOT="$HOME/.gemini/antigravity/skills" ;;
  gemini)      DEST_ROOT="$HOME/.gemini/skills" ;;
  claude)      DEST_ROOT="$HOME/.claude/skills" ;;
  codex)       DEST_ROOT="$HOME/.agents/skills" ;;
  cursor)      DEST_ROOT="$PWD/.cursor/skills" ;;
  copilot)     DEST_ROOT="$PWD/.github/skills" ;;
  windsurf)    DEST_ROOT="$HOME/.codeium/windsurf/skills" ;;
  opencode)    DEST_ROOT="$HOME/.config/opencode/skills" ;;
  workspace)   DEST_ROOT="$PWD/.agents/skills" ;;
  *) echo "Invalid target: $TARGET" >&2; exit 1 ;;
esac

mkdir -p "$DEST_ROOT"

SELECTED=()
if [[ "$INSTALL_ALL" -eq 1 ]]; then
  while IFS= read -r d; do SELECTED+=("$d"); done < <(ls -1 "$SKILLS_SRC")
elif [[ -n "$CATEGORY" ]]; then
  while IFS= read -r d; do SELECTED+=("$d"); done < <(
    python3 - "$CATALOG_JSON" "$CATEGORY" <<'PY'
import json, sys
data = json.load(open(sys.argv[1], encoding="utf-8"))
cat = sys.argv[2]
for s in data["skills"]:
    if s["category"] == cat:
        print(s["name"])
PY
  )
  if [[ "${#SELECTED[@]}" -eq 0 ]]; then
    echo "No skills found for category '$CATEGORY'. Run --list first." >&2
    exit 1
  fi
elif [[ -n "$SKILL" ]]; then
  IFS=',' read -r -a SELECTED <<< "$SKILL"
else
  usage
  exit 1
fi

echo "Installing ${#SELECTED[@]} skill(s) -> $DEST_ROOT ($TARGET)..."
count=0
for s in "${SELECTED[@]}"; do
  s="${s#"${s%%[![:space:]]*}"}"
  s="${s%"${s##*[![:space:]]}"}"
  src="$SKILLS_SRC/$s"
  if [[ ! -d "$src" ]]; then
    echo "Warning: skill not found: $s" >&2
    continue
  fi
  dst="$DEST_ROOT/$s"
  if [[ -d "$dst" && "$FORCE" -ne 1 ]]; then
    continue
  fi
  rm -rf "$dst"
  cp -R "$src" "$dst"
  count=$((count + 1))
done

echo "Done! Installed/updated $count skill(s) in $DEST_ROOT"
