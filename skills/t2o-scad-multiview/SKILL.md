---
name: t2o-scad-multiview
description: Render an OpenSCAD file from multiple angles (iso, top, front, right) and display a stitched multiview grid.
argument-hint: "[file.scad] [--views iso,top,front,right]"
allowed-tools: [Bash, Read]
version: 1.0.0
metadata:
  original-name: "scad-multiview"
---

Render the current (or specified) OpenSCAD file from multiple angles and stitch them into a multiview grid.

## Steps

### 1 — Locate multiview.py

Find it in the plugin install directory:

```bash
MULTIVIEW=$(find ~/.claude/plugins -name "multiview.py" 2>/dev/null | head -1)
echo "${MULTIVIEW:-missing}"
```

**If found**, run it and skip to Step 4:

```bash
python3 "$MULTIVIEW" $ARGUMENTS
```

`$ARGUMENTS` is passed straight through, so the caller can use any supported flags:
- `pawn.scad` — explicit file
- `pawn.scad --views iso,bottom,front,right` — custom views
- `pawn.scad -o out.png --size 1200x900` — custom output / tile size

If `$ARGUMENTS` is empty, `multiview.py` auto-detects the most recently modified `.scad` file.

---

**If missing**, continue with the inline fallback below.

### 2 — Find the target file (fallback only)
- If `$ARGUMENTS` names a file, use that path.
- Otherwise: `find . -name "*.scad" | xargs ls -t 2>/dev/null | head -1`

### 3 — Render and stitch inline (fallback only)
Run all four renders in sequence (capture stderr+stdout; abort on non-zero exit):

```bash
mkdir -p renders
openscad -o renders/view_iso.png   --render --camera=0,0,0,55,0,25,100   --viewall --autocenter --imgsize=800,600 --backend Manifold <file> 2>&1
openscad -o renders/view_top.png   --render --camera=0,0,0,0,0,0,100     --viewall --autocenter --imgsize=800,600 --backend Manifold <file> 2>&1
openscad -o renders/view_front.png --render --camera=0,0,0,90,0,0,100    --viewall --autocenter --imgsize=800,600 --backend Manifold <file> 2>&1
openscad -o renders/view_right.png --render --camera=0,0,0,90,0,90,100   --viewall --autocenter --imgsize=800,600 --backend Manifold <file> 2>&1
```

Then stitch:

```python
python3 - << 'PYEOF'
from PIL import Image, ImageDraw, ImageFont

VIEWS = [
    ("Isometric",  "renders/view_iso.png"),
    ("Top",        "renders/view_top.png"),
    ("Front",      "renders/view_front.png"),
    ("Right",      "renders/view_right.png"),
]

W, H   = 800, 600
GAP    = 6
LABEL  = 28
BG     = (30, 30, 30)
LABEL_BG = (20, 20, 20)
FG     = (220, 220, 220)

canvas_w = GAP + (W + GAP) * 2
canvas_h = GAP + (H + LABEL + GAP) * 2
canvas   = Image.new("RGB", (canvas_w, canvas_h), BG)

try:
    font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 16)
except Exception:
    font = ImageFont.load_default()

for i, (name, path) in enumerate(VIEWS):
    col = i % 2
    row = i // 2
    x = GAP + col * (W + GAP)
    y = GAP + row * (H + LABEL + GAP)

    tile = Image.new("RGB", (W, H + LABEL), BG)
    img  = Image.open(path).convert("RGB")
    img  = img.resize((W, H), Image.LANCZOS)
    tile.paste(img, (0, 0))

    draw = ImageDraw.Draw(tile)
    draw.rectangle([(0, H), (W, H + LABEL)], fill=LABEL_BG)
    bbox = draw.textbbox((0, 0), name, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((W - tw) // 2, H + (LABEL - th) // 2 - bbox[1]), name, font=font, fill=FG)

    canvas.paste(tile, (x, y))

canvas.save("renders/multiview.png")
print("OK")
PYEOF
```

### 4 — Display and describe
Read `renders/multiview.png` with the Read tool.

Describe what you see across all views in three to five sentences: overall shape, notable features visible in specific views, any asymmetry or unexpected geometry. If any view looks wrong (clipping, empty, or artifacts), flag it.

Also surface the manifold stats from any one of the four openscad invocations (they are identical for the same `.scad`): `Status`, `Genus`, `Vertices`, `Facets`. If `Status` is anything other than `NoError`, flag it before describing the views — a broken solid is a more important finding than what it looks like.
