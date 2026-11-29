---
name: t2o-scad-design
description: Design an OpenSCAD model from a description, then iterate with visual feedback until it looks right.
argument-hint: <description>
allowed-tools: [Bash, Read, Write, Edit]
version: 1.0.0
metadata:
  original-name: "scad-design"
---

Design an OpenSCAD model from a description, then iterate with visual feedback until it looks right.

The user's description: $ARGUMENTS

## Steps

### 1 — Plan
Think through the geometry before writing code: what primitives are needed (cube, cylinder, sphere, polyhedron), how they combine (union, difference, intersection, hull, minkowski), and what the key dimensions should be. Keep the plan in your head — do not write it to a file.

### 2 — Write the model
Choose a filename that matches the subject (e.g. `bracket.scad`, `gear_box.scad`). Write the `.scad` file. Follow these conventions:
- Define all key dimensions as variables at the top (never hard-code magic numbers inside geometry calls).
- Use `$fn` for circle/sphere resolution (default `$fn=64` at the top).
- Add a single module that encapsulates the full object; call it at the bottom.
- Keep it readable: one transformation or boolean per line.
- **Multi-part assemblies**: wrap each distinct component in a `color()` call so visual inspection immediately reveals overlaps, gaps, and misalignments. Use clearly different colours (e.g. `"Crimson"`, `"SteelBlue"`, `"DarkOliveGreen"`, `"DarkOrange"`, `"Silver"`). Do not remove the colours later — they cost nothing at render time and make iteration much faster.

**Avoid lower-dimensional tangency in booleans.** The case that produces sliver vertices is when two solids meet at a *lower-dimensional* boundary — in 2D, polygons touching at isolated points or along a single shared circle/edge; in 3D, the extruded equivalent (a shared line or curve along the side walls). Replace that tangent contact with a small overlap.

Concretely:
- Subtracting a hole through a face: extend the subtractor past the face by `eps` on both sides (this is the classic `translate([0,0,-eps]) cylinder(h=h+2*eps)` pattern).
- Two extruded outlines that touch at a single radius (a polygon's corner sitting exactly on a unioned `circle(r)`): drop the polygon's corner radius by a small amount (~0.5mm for radial geometry) so the shapes overlap with positive area.
- Two solids designed to fuse along a flat face of identical outline: this is *not* lower-dimensional contact — Manifold handles coincident faces of positive shared area natively, so leave it alone. Adding `eps` here often makes things worse (introduces a tiny step).

Declare `eps = 0.01;` at the top of the file for axial overlaps. Rule of thumb: if you can describe the contact as "they touch along a line/circle" rather than "they share a face," overlap it.

### 3 — Render and inspect
Run:
```bash
mkdir -p renders
openscad -o renders/preview.png --render --viewall --autocenter --imgsize 1200,900 --backend Manifold <filename.scad> 2>&1
```
`--render` forces full CGAL/Manifold geometry so you evaluate the real solid (not the OpenCSG preview, which can lie in either direction about boolean cleanliness). With the Manifold backend the overhead is negligible.
If the exit code is non-zero, fix all errors and re-render before moving on.

`--render` prints `Status`, `Genus`, `Vertices`, `Facets` to stderr. If `Status` is anything other than `NoError`, the solid is broken (non-manifold, self-intersecting, etc.) — surface the status and fix before proceeding.

Read `renders/preview.png` to see the result.

### 4 — Evaluate
Look critically at the rendering:
- Does the overall shape match the description?
- Are proportions reasonable?
- Any missing features, inverted geometry, or accidental artifacts?

### 5 — Iterate (up to 3 rounds)
If the model needs corrections, edit the `.scad` file, re-render, and re-read the PNG. After each round state what you changed and why. Stop iterating when the model matches the description or you have exhausted 3 rounds.

### 6 — Report
Show the final filename and a one-sentence description of the model as rendered. If any known limitations remain (e.g. a feature is missing), say so.
