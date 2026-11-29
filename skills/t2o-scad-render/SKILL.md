---
name: t2o-scad-render
description: Render the current (or specified) OpenSCAD file to a PNG and report back what the model looks like.
argument-hint: [file.scad]
allowed-tools: [Bash, Read]
version: 1.0.0
metadata:
  original-name: "scad-render"
---

Render the current (or specified) OpenSCAD file to a PNG and report back what the model looks like.

## Steps

1. Identify the target `.scad` file:
   - If `$ARGUMENTS` names a file, use that path.
   - Otherwise find the most recently modified `.scad` file under the working directory with `find . -name "*.scad" | xargs ls -t | head -1`.

2. Render to PNG:
   ```bash
   mkdir -p renders
   openscad -o renders/preview.png --render --projection=ortho --viewall --autocenter --imgsize 1200,900 --backend Manifold <file.scad> 2>&1
   ```
   `--render` forces full CGAL/Manifold geometry instead of OpenCSG preview — preview can fake artifacts (broken-looking teeth, holes that aren't there) or hide real sliver/tangency bugs, so always use `--render` for visual feedback. With the Manifold backend the cost is ~25% wall time on typical models, negligible in absolute terms.

   `--projection=ortho` is the default here because most renders are technical inspections of mechanical parts — orthographic eliminates perspective foreshortening that hides profile errors. For product/marketing-style shots where you want depth, drop the flag and OpenSCAD defaults to perspective.

   Capture stdout+stderr. If the exit code is non-zero, show the full error output and stop.

3. Read `renders/preview.png` with the Read tool so you can see the result visually.

4. Describe what you see: overall shape, visible geometry, any obvious rendering artifacts or missing parts. Be concise — two or three sentences. If `--render` printed manifold stats (Genus, Vertices, Facets, Status), surface them — a sudden jump in vertex count for the same logical geometry usually means sliver/degenerate faces from a boolean tangency.

5. If OpenSCAD printed any warnings (even on success), surface the most important ones.
