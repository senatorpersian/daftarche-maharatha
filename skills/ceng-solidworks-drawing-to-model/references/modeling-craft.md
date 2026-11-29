# SolidWorks 3D modeling craft (the constructive side)

`SKILL.md` §0–4 covers the **defensive** side of drawing→model: read the drawing fully, don't guess, verify with `analyze_model`. This reference covers the **constructive** side — how to build a part that is faithful, robust, and edits predictably. Load it whenever building or reproducing a part, not just reading one. Rules are grounded in the sources at the bottom plus lessons already paid for in this project's memory.

The one-line test for a good model: **would it survive a dimension change and rebuild without errors, and does its mass/volume match the target?** Everything below serves that.

## 1. Plan before you sketch
- **Pick the base feature first** — the largest, most-defining volume. Decide extrude vs. revolve vs. sweep before drawing anything (§5).
- **Decide the build order up front:** base solid → additive bosses → subtractive cuts → dress-up (fillets / chamfers / draft) **last**. Dress-up features are cosmetic and the most fragile to upstream change; adding them early makes every later edit risk a rebuild error.
- **Spot symmetry early.** If the part is symmetric about a plane, plan a **Mid-Plane** extrude and **Mirror** so you build and dimension only half.

## 2. Establish the origin deliberately — design intent starts here
- The origin location **is a design decision**, not an afterthought. The Design Intent Workbook states it explicitly for every part ("origin undefined", "at the center", "at the lower-left front corner", "at the center of the rounded end"). Choose it to match how the part is dimensioned or how it mounts.
- **Put symmetry planes through the origin** so Mid-Plane extrude and Mirror work cleanly, and so a symmetric part stays symmetric when a dimension changes.
- For a part symmetric about a plane, **sketch on the standard plane (Front/Top/Right) and use the Mid-Plane end condition** — do not sketch on a face at z=0 and extrude one direction; that throws the symmetry off the origin.

## 3. Fully define every sketch — relations first, dimensions second
- **Every sketch must be fully defined (black) before it becomes a feature.** Under-defined sketches drift unpredictably when an upstream reference edits, and no one can verify the design intent was honored.
- **Add geometric relations before dimensions:** coincident, symmetric, equal, midpoint, concentric, collinear, tangent, horizontal/vertical. Then add the **minimum** dimensions needed to lock what's left. Over-constraining slows the solver and makes edits fight each other.
- **Symmetry:** a construction **centerline** + a **Symmetric** relation. **Centering:** a **Midpoint** relation. **Tie repeated sizes to one number:** an **Equal** relation (so "the two holes are controlled by one dimension").
- **Dimension the smallest values first** so geometry doesn't flip or self-overlap as you enter numbers.

## 4. Robust references — where you sketch and what you dimension to
- **Prefer standard reference planes (or reference planes driven by variable dimensions) over model faces for placing sketches.** A face can vanish or renumber when an upstream feature changes; a plane won't. This is the parametric-robustness rule *and* it dovetails with our own MCP lesson that a face's local 2D→XYZ mapping is not guaranteed stable across features (`SKILL.md` §2 — probe or re-verify after `create_sketch(on_face=True)`).
- When you must reference geometry for a relation, **select a face or a body** — those give the most robust relations (they survive edge add/remove) — rather than an individual edge. **Dimension from axes** in preference to edges or faces.
- **Name the features and planes you will reference later**, so intent is legible and survives edits.

## 5. Choose the right feature
| Want | Feature | Notes |
|---|---|---|
| Prismatic / constant cross-section | **Extrude** | Use **Mid-Plane** for symmetry about the sketch plane |
| Part of revolution (shaft, pulley, spacer, pawn) | **Revolve** | Sketch the half-profile + a centerline. **Dimensioning to the centerline gives diameter dims automatically** |
| Constant profile along a path (tube, the HW8 sign pole) | **Sweep** | Profile ⟂ path at start |
| Cross-section changes along length | **Loft** | Guide curves for control |
| Thin wall / web / stiffener | **Rib** or **Thin feature** | |
| Standard hole | **Hole Wizard** | Produces correct callouts downstream in the drawing |

- **End conditions carry intent.** Use **Through All** for a hole meant to always pass through, **Up To Next/Surface** for a boss meant to always meet a face — not a blind number that silently becomes wrong when the part resizes. The workbook flags "the hole is a through hole" as design intent for exactly this reason.

## 6. Repeat features with pattern/mirror, never hand copies
- **Mirror** (feature or body) for symmetric features: build and dimension one, mirror the rest — they stay tied to the original.
- **Linear / Circular pattern** for repeated features (bolt circles, lug arrays): one seed + a count drives all instances. A **circular sketch pattern** handles hole rings ("5 holes controlled by a circular pattern, equal spacing").
- **Never model N identical features by hand.** It's fragile, and it produces N separate callouts on the drawing instead of one grouped "NX ⌀…" note (drawing rule 14, `SKILL.md` §6.2).

## 7. Relational design intent — equations, link values, global variables
- When one dimension should **track** another (ID follows OD, a slot stays centered as the body grows, one diameter scales with another), enforce it with an **Equation / Global Variable / Link Value**, not a static number that you'd have to hand-update.
- Two flavors the workbook distinguishes, pick per the stated intent:
  - *"As A increases, B stays constant"* → independent dimensions.
  - *"As A increases, B maintains the original clearance"* → **B = f(A)** via an equation (e.g. `edge = (OD − ID)/2`).

## 8. Order features for robustness, and re-query after topology changes
- **Additive → subtractive → dress-up.** Fillets and chamfers go last.
- On a complex tree, **group features into folders** (Holes, Fillets, Mounting) so the intent reads at a glance.
- **Edge/face indices go stale the instant any topology-changing feature (cut, boss, fillet, chamfer) is applied.** This caused a real asymmetric-chamfer bug in this project (`SKILL.md` §5). In the MCP flow: **re-call `analyze_model(edges|faces)` fresh before selecting for the next feature; never reuse indices across a topology change**, even in the same session.

## 9. Verify with mass properties — the objective grader
- After the part is built, **`GetMassProperties` (mass, volume, center of gravity) is the single best objective check** against a known answer. CSWA/CSWP practice parts publish these values; a class answer key often does too. This is the modeling equivalent of the hand-calc validation that made the Simulation pipeline trustworthy.
- **Set the correct material/density first**, or compare **volume** (geometry-only, density-independent) instead of mass.
- Combine with the topology counts + per-face area hand-checks already in `SKILL.md` §2: **volume within ~0.1–1% *and* matching face/edge counts = a faithful model.** A mass-property miss localizes the defect to a wrong dimension or a missing/extra feature.

## 3.5 Frozen coordinates cost you the drawing — decide this BEFORE the first entity
`add_sketch_entity`'s docstring tells you to rebuild from exact coordinates and skip constraints, and for a pure geometry round-trip that is right. But it has a consequence it does not mention, and it bit a real build (Practice Problem 1.17, 2026-07-25): **a sketch built from frozen coordinates has almost no driving dimensions, so the drawing has nothing to import.** `auto_dimension_drawing` inserted exactly one dimension (the extrude depth) on a part whose source drawing carries nine.

Worse, the obvious repair does not work. Adding dimensions to the finished sketch afterwards gets you two problems at once. SolidWorks has already inferred its own relations from the coincident endpoints, so your dimensions collide with them and the sketch goes **over-defined**; and the dimensions get created as **reference/driven**, which `InsertModelAnnotations3` will not pull into a view no matter what you pass in the `Types` bitmask. The geometry stays perfect (volume unchanged to 8 ppm) and the drawing stays undimensioned. You have paid the cost and got nothing.

So choose up front, by what the part is for:
- **Geometry only** (a body to mesh, export, or measure): frozen coordinates are fine. Accept that any drawing off it will be bare.
- **Anything that needs a dimensioned drawing:** build it the §3 way, relations first and dimensions second, so the driving dimensions exist natively and the drawing can import them. This also satisfies the "all sketches are fully-defined" design intent that CSWA practice parts state explicitly.

Retrofitting is the one path that does not work. If you find yourself with a frozen sketch and you need the drawing, rebuild the sketch rather than dimensioning the existing one.

## 9.5 Bulk entity creation — turn off the display, or SolidWorks does the work N times
When a script adds many sketch entities in a row (a spline point cloud, a hole ring, a traced profile), SolidWorks by default solves and redraws after **every single one**. That is the same class of repeated-heavy-call problem that hung the drawing pipeline (`SKILL.md` §5), and it has the same shape of fix.

`ISketchManager` exposes two booleans, both verified present on this install (v33.5.0.53):
- **`AddToDB = True`** — adds entities straight to the database, skipping the inference/snapping solve per entity. Also stops SolidWorks silently auto-adding relations you didn't ask for, which matters when you are placing exact computed coordinates and do not want a stray coincident or horizontal relation attaching itself.
- **`DisplayWhenAdded = False`** — suppresses the redraw per entity.

Set both before the loop, restore both after, then `EditRebuild3()` once. `IModelDoc2` also carries `SetAddToDB` / `SetDisplayWhenAdded` / `GraphicsRedraw` for the same purpose at document level.

Two cautions. `AddToDB = True` means you get **no** automatic relations, so the sketch will be under-defined until you add them yourself — which is the right trade when placing computed coordinates (§3 still applies, define it explicitly afterward), and the wrong one if you were relying on inference. And **always restore the flags in a `finally`**, because leaving `DisplayWhenAdded = False` set makes the UI look frozen to a human afterward.

## 10. A ready-made practice ladder
The **Kirk Barnes Design Intent Workbook** (source below) is a graded ladder — each part isolates one concept and lists explicit design-intent bullets to model against, so you can verify with mass properties afterward:

- **Plate with Hole** — one sketch controlling coplanar features; Through All
- **Bracket** — origin at a rounded-end center; symmetry via centerlines
- **Locator** — Equal relations, Link Values, fillet-last ordering
- **Step Block** — construction lines, Midpoint + Equal relations
- **Spacer Plate** — circular sketch pattern
- **Guide Roller / Spacer (revolve)** — revolve + diameter-from-centerline; equation-linked diameters
- **Locating Block** — Mirror for lugs, extrude at an angle, reference sketch
- **Link Arm** — multibody bridging, draft (neutral plane), reference planes
- **Bracket-4** — Mirror / Convert / Offset / Trim, then a decimal-dimensioned drawing

## Sources
- [Design Intent — Workbook, Kirk Barnes, CSWA](https://blog-assets.solidworks.com/uploads/sites/3/di_workbook-barnes.pdf) (official SolidWorks blog assets) — the design-intent vocabulary, origin/symmetry/relation/pattern/equation principles, and the practice ladder in §10.
- [Efficient SOLIDWORKS Modeling — SolidPractices, Dassault Systèmes](https://forum.solidworks.com/wiki/aGgKRBg_T16hrkzsbwUBsQ/efficient-solidworks-modeling) — fully-defined sketches, minimum relations, feature order, performance.
- [SOLIDWORKS Feature Tree Organization, Javelin](https://www.javelin-tech.com/blog/2017/10/solidworks-feature-tree-organization/) — tree/folder organization.
- [How robust are your SolidWorks CAD models?, IDC](https://www.idc.uk.com/news/2020-1/robust-solidworks-cad-models/) — sketch on planes not faces, dimension from axes, select faces/bodies for robust relations.
- [How and when to use Fully Define Sketch, HawkRidge](https://hawkridgesys.com/blog/how-to-use-fully-define-sketch-in-solidworks) — fully-defining rationale.
