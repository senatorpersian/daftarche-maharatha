---
name: t2o-scad-iterate
description: Look at the current rendering of an OpenSCAD model, identify problems, and apply fixes — up to 5 rounds.
argument-hint: "[file.scad] [goal or change request]"
allowed-tools: [Bash, Read, Write, Edit]
version: 1.0.0
metadata:
  original-name: "scad-iterate"
---

Look at the current rendering of a model, identify problems, and apply fixes — up to 5 rounds.

Goal / change request from user: $ARGUMENTS

## Steps

### 1 — Identify the target file
If `$ARGUMENTS` names a `.scad` file, use it. Otherwise find the most recently modified one:
```bash
find . -name "*.scad" | xargs ls -t 2>/dev/null | head -1
```

### 2 — Render current state
```bash
mkdir -p renders
openscad -o renders/preview.png --render --projection=ortho --viewall --autocenter --imgsize 1200,900 --backend Manifold <file.scad> 2>&1
```
`--render` forces full CGAL/Manifold geometry — critical for iteration because OpenCSG preview can both invent artifacts and hide sliver/tangency bugs. With Manifold the overhead is negligible. `--projection=ortho` is used because iteration is a technical-inspection workflow — drop the flag if perspective is needed.
Read `renders/preview.png`. Read the `.scad` source file so you understand the current implementation. Capture the `Status`, `Vertices`, and `Facets` lines from openscad's stderr — these are your baseline for round-over-round comparison.

### 3 — Diagnose
Based on the user's goal and what you see in the render, list the specific changes needed. Be precise: name the variable, module, or geometry operation to change and what the new value/logic should be.

**Visual inspection checklist for mechanical assemblies:**
- **Missing colours**: if this is a multi-part assembly and all parts share the same colour, add a `color()` call to each distinct component before inspecting — it's almost impossible to spot clipping or gaps when everything is the same shade.
- **Floating / detached parts**: do teeth, fins, or other features visually disconnect from the body they should be attached to? This usually means the feature polygon's root radius doesn't match the body surface radius — align them.
- **Clipping between mating parts**: do two differently-coloured parts bleed into each other at a contact zone? Check that the dedendum (valley depth) on each gear/part is at least as deep as the mating part's addendum, plus running clearance. For external gears: body circle = `pitch_r - tooth_h - clearance`. For internal (ring) gears: bore = `ring_root_r + clearance`.
- **Internal mechanism hidden by an enclosure**: if the assembly has a cover, plate, or shell that hides the moving parts, confirm the mechanism looks correct with that cover removed *before* reporting the model as done.

### 4 — Iterate (up to 5 rounds)
For each round:
1. Apply exactly the changes identified (edit the `.scad` file).
2. Re-render to `renders/preview.png`.
3. Re-read the PNG.
4. Assess: did the change produce the intended result? Are there new issues?
5. Compare `Vertices` to the previous round. A jump >10% for the same logical geometry is a smell for sliver vertices from boolean tangency — call it out. A drop after a fix is confirmation the fix worked. Also flag any `Status` that isn't `NoError`.
6. If the goal is met, stop. Otherwise diagnose the next problem and continue.

After each round, write one line: what you changed, the new `Vertices` count, and whether it helped.

### 5 — Final report
State what the model looks like now and whether the user's goal was fully achieved. If something couldn't be fixed in 5 rounds, explain why.
