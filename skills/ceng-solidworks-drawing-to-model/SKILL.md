---
name: ceng-solidworks-drawing-to-model
description: Use whenever building a SolidWorks part from a dimensioned engineering drawing/image via the SolidWorks MCP tools (ensure_ready, create_sketch, add_sketch_entity, extrude_feature, analyze_model, add_edge_feature, etc.) — including practice problems, or any "build this part from this drawing" request. ALSO use for the reverse direction — producing a dimensioned engineering drawing FROM a finished model/part (create_drawing, add_drawing_view, auto_dimension_drawing, reposition_view, reposition_annotation, the auto_layout.py pipeline) — including "make this look professional," "run the drawing pipeline," or any request to check a drawing against real drafting standards. Also covers which SolidWorks MCP server to use and how to connect to it.
metadata:
  original-name: "solidworks-drawing-to-model"
---

# SolidWorks: drawing → model

This skill exists because a first real attempt (2026-07-15, `modeling-practice-15.jpeg`, a wedge bracket) produced a part with several silently-guessed dimensions, which the user rightly called "not great." The fix is a stricter reading pass **before** any tool call, not better guessing.

> **§0–4 below are the *defensive* modeling rules (read carefully, don't guess, verify). For the *constructive* craft of building a robust, faithful part — base-feature choice, origin/symmetry, fully-defining sketches, feature selection, pattern/mirror, relational intent, and mass-property validation — read [`references/modeling-craft.md`](references/modeling-craft.md). Load it whenever building or reproducing a part.**

## 0. Which MCP server, and how to connect

- Use **[`cyounghabs/mcp-server-solidworks`](https://github.com/cyounghabs/mcp-server-solidworks)** — a fork of upstream [`eyfel/mcp-server-solidworks`](https://github.com/eyfel/mcp-server-solidworks) (AGPL-3.0), which is where the server itself comes from. It works — boss-extrude and cut-extrude both succeed reliably.
- **Use the fork, not upstream.** The drawing workflow below depends on `auto_layout.py` (§5) and on the `reposition_view`, `reposition_annotation`, `delete_drawing_dimension` and `delete_center_mark` tools — **none of which exist in the upstream repo.** Pointing at upstream gets you a server that silently lacks half of what this skill tells you to call.
- **`<MCP_REPO>` throughout this skill means wherever that repo is cloned on the machine you're running on.** Don't assume a path and don't hardcode one into a script — resolve it at runtime by reading the `solidpilot` server's `command` entry out of `~/.claude.json`; the directory above that `python.exe`'s `adapters/claude/` is the repo root. (On the machine this skill was written on it happens to sit at `C:\Users\<user>\dev\mcp-server-solidworks`, which is why several of these notes used to hardcode an absolute path — that broke portability for anyone else and was fixed 2026-07-25.)
- **Do not use `andrewbartels1/SolidworksMCP-python`.** Its `create_cut_extrude` proved unfixably broken across two separate debugging sessions.
- If the MCP server isn't registered/visible as a tool in the current session (mid-session `claude mcp add` doesn't retroactively expose tools), **don't block on that** — drive it directly instead. Write a small Python script using the venv at
  `<MCP_REPO>\adapters\claude\.venv\Scripts\python.exe`
  that imports `execution_client` from `adapters\claude` and calls `ec.call_tool(tool_name, operation_id, state_version, params)` directly, tracking `state_version` from each response (mirrors exactly what `server.py`'s `_call()` helper does — see that file for the retry-on-`INVALID_STATE_VERSION` pattern). Run it via Bash. This is faster and more reliable than fighting session/registration timing.
- Call `ensure_ready()` first. Check `activeDocument` in the response — if the user says they already have a part open, **do not call `open_new_part`**; attach to what's already active. Creating extra parts wastes memory and violates standing instructions (see §4).
- For raw COM method signatures, `swConst` enum values, and known late-binding gotchas (independent of which MCP server you're driving), consult the `solidworks-api` skill — it's reference documentation, not a competing execution path; the MCP server above is still how you actually talk to SolidWorks.

## 0.5. Read `get_recipe` before building anything — it's already installed, don't skip it again

The server repo ships its own rules document (inherited from upstream), served section-by-section via the `get_recipe` MCP tool (or read directly at `cad-planner/recipe-usage.md` in the server repo if the tool isn't registered this session). **The first wedge-bracket attempt never consulted this — that gap is a real cause of the "not great" result, not just insufficient guessing-avoidance.** Call `get_recipe('index')` first to see what's covered, then pull the sections relevant to the task at hand — at minimum `mapping_part` and, for any "build this part from a drawing" request, the **reverse-reconstruction reading discipline**, which says explicitly:

- **Dimension NAMES/positions are not feature-location truth.** Don't infer which feature a dimension belongs to from where it sits on the page or what it's labeled — resolve it from geometry (the round-trip topology check) when it's ambiguous, exactly the situation that produced the box-overhang and notch-depth guesses last time.
- **Through-vs-blind is decided by dimension OWNERSHIP, not appearance.** A hole/slot whose position dimensions belong to the base sketch goes through the base extrude; don't eyeball a section view and guess "looks blind."
- **Extract every profile detail (corner counts, sharp vs. filleted vertices, exact rectangles) on the FIRST read**, before sketching — count arcs by radius/region up front so a miss isn't discovered after cutting.
- **Verification is formal, not a vibe check:** rebuild in a fresh document (`rebuild_from_ir` if working through the IR flow, or `analyze_model` diffing manually otherwise) and require topology counts to match exactly plus volume/area within 1% — this is stricter than "the face area looked about right," which is what §2 below currently describes and should be treated as the floor, not the ceiling.

If a future task is "reproduce this existing SolidWorks part/drawing" (not "build a new part from a hand-dimensioned exercise image"), the full IR flow (`get_recipe('contract')` + `canonicalization` + `mapping` + the matching vocabulary section, then `submit_feature_graph`/`rebuild_from_ir` + `compare_parts`) is the actual intended tool for the job — read the whole recipe before starting, not just the reconstruction-discipline bullets above.

## 1. Read the ENTIRE drawing before writing any coordinates

Do this as an explicit, visible pass — not silently in your head:

1. **Transcribe every dimension** in the drawing to a list: value, which view it's in, orientation (horizontal/vertical/angular), and what it appears to bound (a full edge, a position from a datum, a diameter, etc.).
2. **Group dimensions into chains per axis per view.** A chain is a set of dimensions that should sum to a known overall dimension (e.g., three sub-lengths that should sum to the overall length given elsewhere). For every chain you can construct, **check the arithmetic**. If it doesn't sum cleanly, you have mis-assigned something — don't proceed on a chain that doesn't add up.
3. **Prefer solving for unknowns via unambiguous constraints over reading them off pixel positions.** An angle + one known endpoint + one known height is a hard constraint (trig gives an exact answer); a dimension's on-image position, read from memory or a rough description, is soft and error-prone. When the two disagree (as happened today: a 30° angle computed a flat-top length of ~1.02", but a separately-read "1.40" label implied something else), **trust the hard constraint and flag the discrepancy explicitly** rather than picking whichever number "feels right."
4. **List every dimension you could NOT place with confidence** (e.g., an unlabeled hole depth or vertical position, an unlabeled cut depth). This is the single most important output of this step.
5. **Before touching SolidWorks, surface that list to the user and ask**, rather than filling gaps with a guess and mentioning it only in a post-hoc report. A guess presented after the model is already built reads as "I built the wrong thing and I'm telling you now"; a question asked before building reads as diligence. Only proceed on an unflagged guess if the ambiguity is genuinely trivial (e.g., "flush" vs. "centered" with a sub-0.01" difference) — anything that changes visible geometry gets asked about first.

## 2. Build incrementally, verify with `analyze_model` at every step

This mirrors the tool's own design (its docstrings say this explicitly — trust them):

- After each sketch entity, sanity-check `result_geometry` if present.
- After each extrude/cut, call `analyze_model(analysis_type="bodies")` and `analyze_model(analysis_type="faces")`. For every resulting planar face, **hand-check its area/position against the drawing's numbers** (shoelace-formula area for polygons, simple products for rectangles) before moving to the next feature. A face area that doesn't match your hand calculation means the previous step is wrong — stop and fix it there; don't build on top of a bad feature hoping it averages out.
- When sketching on an existing face (`create_sketch(on_face=True, face_index=...)`), the face-local 2D coordinate mapping to global XYZ is **not guaranteed** to match a previous session's face (different face, possibly different convention). Either probe it with a small test entity and a subsequent geometry check, or verify the resulting feature's face positions immediately after extruding and be ready to redo it if the mapping guess was wrong. Don't assume a face-local convention carries over silently.
- Use `face_index` from `analyze_model(analysis_type="faces")` for sketch placement and `edge_indices` for fillets/chamfers — never coordinate-guess when an index is available; it's robust to selection ambiguity that coordinates aren't.

## 3. Report format when you believe the part is done

Don't just report success. Structure the report as:
- **What's confirmed** — features whose resulting geometry (area/volume/position) matched a hand calculation from the drawing exactly or near-exactly.
- **What's assumed** — every gap identified in step 1.4/1.5 that you proceeded on anyway, with your reasoning and what specifically to check.
- If assumptions are load-bearing (change the part's actual shape, not just cosmetic placement), lead with those *before* declaring the part complete — don't bury them at the end after a confident-sounding summary.

## 4. Session hygiene (standing instructions, apply regardless of which drawing/part)

- Don't create new part documents unnecessarily — attach to the one the user has open. Memory usage was flagged as a real problem previously.
- If a new part is genuinely required, close only the immediately-previous one you opened — not a bulk close of everything open.
- Don't loop on near-identical failed attempts. When a fix doesn't work, gather new diagnostic information (raw COM/API introspection, a known-good reference like a recorded macro, comparing against a working analogous feature) before retrying — don't just vary parameters blindly.

## 5. Model → drawing: which tools, and the reliability lessons already paid for

Everything in §0–4 above is about the reverse direction (drawing → part). This section is the forward direction: given a finished part, produce a clean, dimensioned engineering drawing.

**Tools** (all in the same `cyounghabs/mcp-server-solidworks` execution layer as §0): `create_drawing`, `add_drawing_view`, `auto_dimension_drawing`, `auto_center_marks`, `add_hole_callout`, `add_section_view`, `analyze_drawing` (per-view `outline` bounding box, per-dimension `pos` — both added specifically to support this workflow), and two custom additions built for this project — `reposition_view` (moves a view via `IView.Position`) and `reposition_annotation` (moves a dimension/callout/note via `IAnnotation.SetPosition`, targeted by current on-sheet coordinate, not by name — the same driving-dimension name can appear in more than one view).

**Underneath those MCP tools, the raw COM signatures are now documented and verified** in the `solidworks-api` skill's [`references/verified-api.md`](../solidworks-api/references/verified-api.md), reflected straight out of this machine's `SolidWorks.Interop.sldworks.dll` v33.5.0.53. Consult it whenever a tool needs extending or a wrapper looks like it's dropping a parameter. Three facts from it that bear directly on this pipeline:
- `NewSheet4` and `SetupSheet5` both take a **`FirstAngle` bool** — pass `false` for US third-angle projection, which is what the MEGN324 guidelines assume. Worth confirming the template isn't silently first-angle.
- `swDwgPaperAsize = 0` is US Letter landscape, which independently corroborates the measured 0.2159×0.2794 m sheet. A3 is 8. This is why "never assume A3" was the right call.
- `IView.GetOutline()` returns `[xmin, ymin, xmax, ymax]` in sheet meters, and `IAnnotation.SetPosition(x, y, z)` returns a bool — check it, since a silently-false return would explain a "moved successfully" report that didn't move anything.

**Use the pipeline, don't hand-place things.** `<MCP_REPO>\adapters\claude\auto_layout.py` (see §0 for resolving `<MCP_REPO>`) — call `auto_layout_drawing(part_path)`. It creates the drawing, places 4 standard views on a MEASURED sheet (never assume A3 — this machine's actual template renders **Letter, 0.2159×0.2794m**, confirmed by reading `Sheet1`'s outline at runtime, not by trusting the `create_drawing` C# code's own comments), corrects any off-sheet/overlapping view, auto-dimensions, then walks any dimension/callout that lands on model geometry or another label away in small damped steps until it clears.

**Known reliability limits — read before running, don't rediscover them:**
- **Repeatedly calling `analyze_drawing(include_geometry=True)` hangs SolidWorks.** That call forces a full rebuild+redraw+re-zoom; calling it once per correction pass (the pipeline's own early version did up to 18 times) destabilized the app badly enough to need a forced process restart — twice. The current version reads geometry ONCE per run and re-syncs only dimension positions between passes via the cheap `include_geometry=False` call. If you're calling these tools directly (not through the pipeline), obey the same rule.
- **It can still hang anyway**, especially when repositioning several annotations in a crowded view in quick succession. If a call times out and a follow-up `get_health()` also times out, SolidWorks is actually stuck — don't keep retrying blind. Recovery (confirmed safe on disposable test/scratch documents, always confirm nothing unsaved is at risk first): `Stop-Process -Force` on both `SLDWORKS.exe` and `SolidworksExecution.exe`, then `ensure_ready()` relaunches both fresh.
- **A tiny view (a "right"/end-on view of a thin part) may not have room for every dimension label with full clearance.** The damped step schedule prevents the labels bouncing forever, but can settle into a still-imperfect arrangement in a genuinely cramped view. Always independently re-verify (next section) rather than trusting the pipeline's own returned report — it has under-reported real collisions before.
- **Edge/face indices go stale the moment a topology-changing feature is applied.** This bit an actual build (2026-07-21): two chamfers were applied back-to-back using edge indices from a SINGLE `analyze_model(edges)` call made before either chamfer existed. The first chamfer renumbered the model's edges; the second chamfer's "edge 26" now pointed at a different, unintended edge, producing a real one-sided asymmetric cut that only got caught by comparing left/right face areas after the fact. **Re-query `analyze_model(edges)` fresh after EVERY feature that changes topology (any cut, boss, fillet, or chamfer) before selecting an edge for the next one** — never reuse indices across a topology change, even within the same build session.

**Verification is not optional and the pipeline's own report is not sufficient.** After any drawing-generation run, re-check from scratch: read `analyze_drawing(include_geometry=True)`, confirm every view's `outline` is within the sheet's usable area (sheet size minus margin minus title-block reservation) and no two `outline`s overlap, then for every dimension with a `pos`, check its distance to every geometry line in its view (should be ≥ your offset threshold) and to every other dimension's `pos` in that view (should also clear). This independent check has caught real bugs — including exact-duplicate dimension positions and a runaway leader line — that the pipeline's own "moved successfully" report missed or misreported.

## 6. Drafting standards (MEGN324 "Mechanical Drawing – Best Practices")

Source: the MEGN324 "Mechanical Drawing – Best Practices" handout (`Drawing_Guidelines.pdf`), 19 numbered rules. It's a course handout held locally, not something in the server repo — the 19 rules are summarised below in full, so **this section stands on its own and you do not need the PDF to apply it.** (It previously cited an absolute `OneDrive\Desktop` path that only existed on one machine.) A drawing that's merely "not overlapping" (§5's bar) isn't automatically a professional one — these are the actual standard it's judged against. Sorted by what to actually do about each.

### 6.1 Already true by default — don't add extra work here
- **Rule 1** (every dimension needs a tolerance, direct or via a title-block general note) and **rule 19** (tolerances apply to full depth/length/width unless noted) — the SolidWorks drawing template's stock title block already carries this ("FRACTIONAL ± 1/16, ANGULAR: ± 1°, X.X ±0.030, X.XX ±0.010, X.XXX ±0.005 UNLESS OTHERWISE SPECIFIED"). Don't add per-dimension tolerance overrides unless a feature genuinely needs a tighter spec than the general note gives it.
- **Rule 12** (extension lines may cross extension lines) — permissive; don't spend effort avoiding this, it's only dimension LINES (rule 11) that can't cross.
- **Rule 16** (a 90° angle is implied, uses the general angular tolerance) — don't add explicit 90° callouts for right angles.
- **Rule 18** (no positional tolerance in a feature control frame → conventional coordinate tolerancing is assumed) — we aren't emitting GD&T feature control frames at all currently, so plain coordinate dimensioning (what the pipeline already does) is the compliant default, not a gap.

### 6.2 Concrete, checkable rules — real gaps in the current pipeline, fix these before calling a drawing "standards-compliant"
- **Rule 9 (offset .375" from the outline)** is the actual numeric spec for the collision-avoidance work in §5 — **VERIFIED CORRECT 2026-07-25, no longer a gap.** `auto_layout.py`'s `dimension_and_fix_collisions` already defaults `line_threshold=0.009525` (= 0.375in) at `:275`, with a comment at `:281` recording that this is the standard's number rather than an empirical guess. This bullet previously warned that the constant might still be at a smaller ad-hoc value and that a "clean" verification pass therefore couldn't be trusted — that warning was stale and is what you should ignore, not the passing result. Still true going forward: if you ever lower the constant, a smaller threshold will silently pass dimensions that are too close by this standard.
- **Rules 7 + 10** (don't duplicate a dimension across views; put all dimensions for one feature in a single, well-chosen view) — **FIXED AND VALIDATED 2026-07-24.** This bullet previously read "not yet fixed, no delete-dimension tool exists," which was stale; the fix shipped that same day and this text simply never got updated. What exists now:
  - Execution-layer tool **`delete_drawing_dimension(px,py)`** in `SolidWorksService.Drawing.cs` — selects the display dim at a sheet point, deletes only the drawing annotation and leaves the model's driving dimension untouched, and verifies by watching the total display-dim count drop (`DeleteSelection2`'s bool return is unreliable, so it falls back to `EditDelete`).
  - Python post-pass **`_dedupe_dimensions`** in `auto_layout.py` — groups dims by `FullName`, keeps the best-priority view (front < top < right < others < isometric=9), deletes the rest. Runs right after `auto_dimension_drawing` and before the heavy geometry read.
  - Stress-tested on `TestPlate2.SLDPRT` (100×60×12, 3 through-holes, 6 driving dims): 3 real cross-view duplicates removed with correct priority, every dim ended in exactly one view, isometric clean.

  **Do not rebuild this.** If it looks broken, debug the existing tool rather than writing a new one.

  **The "maybe the wrapper just isn't forwarding the flag" theory is DISPROVEN (2026-07-25) — don't re-investigate it.** `InsertModelAnnotations3`'s fourth parameter is `DuplicateDims` (bool), and the whole chain is correct: `server.py:659` takes `eliminate_duplicates` and forwards it (`:678-679`), `auto_layout.py:316` passes `True`, `SolidWorksService.Drawing.cs:849` reads it, `:869` inverts it correctly as `bool duplicateDims = !eliminateDuplicates`, and `:874` passes it in the right positional slot for the verified signature. Nothing overwrites it in between. **SolidWorks simply ignores `DuplicateDims=false`**, so the post-pass is genuinely required and suppressing at insert time is not available. Note `ExecLog.Write` at `:882` logs `allViews`/`includeUnmarked`/`types` but NOT `duplicateDims`, which is why this needed a code read rather than a log check — worth adding to that format string.
- **Rule 13** (centerlines/center marks ONLY on a feature actually being dimensioned/referenced in that view) — **RE-EVALUATED 2026-07-24: the feared "marks on every view" behavior does NOT occur on a normal part.** `AutoInsertCenterMarks2` only marks a hole in the view where it projects as a real circle (its axis view), which for a single-face hole is also the view where it's dimensioned — so SW already satisfies rule 13 there. A genuine violation needs an unusual case (holes on multiple faces, or a hole deliberately dimensioned in a different view than its circular one). Infrastructure now exists for that rare case: `analyze_drawing` returns per-view `center_marks:[{pos}]`, and **`delete_center_mark(px,py,tol)`** removes one by position. A speculative blanket prune was deliberately NOT wired in (it would risk deleting legitimate marks). One real artifact seen on the 3-hole test plate: **6 center marks reported for 3 holes** (some exact-duplicate positions) — unresolved whether the reader double-walks (GetFirstCenterMark/GetNext) or SW inserts pairs; check `CountCenterMarks` vs `IView.GetCenterMarkCount` before acting.
- **Rule 14** ("NX DIM" for N identical features, e.g. "2X ⌀.094" for the paired axle holes instead of two separate identical callouts) — **ANSWERED 2026-07-25, it IS native.** `InsertModelAnnotations3`'s second parameter is a `Types` bitmask of `swInsertAnnotation_e`, and that enum contains **`swInsertInstanceCounts = 16`**, which is exactly the "NX" instance-count prefix. So the call is `InsertModelAnnotations3(Option, swInsertDimensions | swInsertInstanceCounts, AllViews, DuplicateDims, HiddenFeatureDims, UsePlacementInSketch)` = `(0, 8|16, ...)`. No manual note construction needed. Verified against `SolidWorks.Interop.swconst.dll` v33.5.0.53 on this machine — see the `solidworks-api` skill's [`references/verified-api.md`](../solidworks-api/references/verified-api.md) for the full bitmask. Still needs wiring into the execution layer and testing on a real 2-hole part.
- **Rule 11** (dimension lines can't cross each other) — the line segments ARE now exposed (2026-07-24): each dimension in `analyze_drawing` carries `lines:[[x1,y1,x2,y2],...]` from `IDisplayDimension.GetDisplayData()`→`IDisplayData.GetLineCount/GetLineAtIndex`. BUT the coordinate frame is non-obvious and NOT yet decoded: on the test plate a 100mm width dim's segments came back with x-coords near 0 and y-stubs 50mm apart (= 100mm × the 0.5 view scale), i.e. a rotated/scaled view-local frame, not the sheet frame the label `pos` uses. A reliable crossing check needs that frame reverse-engineered first (same class of effort as the GetPolylines7 / ADR-035 decode). Detection was deliberately NOT shipped half-working; the reader is in place for whoever finishes the decode.
- **Rule 8** (never dimension to a hidden/dashed line) — not currently checkable. The per-view geometry read (`ReadViewGeometry` / `GetPolylines7`) doesn't currently distinguish hidden from visible edges, so there's no way to tell if a dimension landed on one. Would need extending the C# reader (same pattern as the `outline`/`pos` additions in §5) before this can be automated.
- **Rule 17** (holes need diameter AND depth, both toleranced, except THRU holes which only need diameter toleranced) — SolidWorks' native hole callout likely auto-appends "THRU" for a genuine through-hole, but this has not been explicitly verified against an actual exported drawing. Check the literal callout text next time rather than assuming.

### 6.3 Judgment calls — guidance, not something the pipeline can enforce
- **Rule 4** (pick the front view that best describes the part) — the pipeline defaults to SolidWorks' named "front" view (tied to the part's own Front Plane), which is whatever plane the model happened to be built against, not necessarily the most descriptive view. No current heuristic picks a better one; treat this as a manual override point (pass a different `view_specs` order/selection) when the default front view is a poor choice.
- **Rule 5** (remove hidden lines when necessary for clarity) — `add_drawing_view`'s default is HLV (hidden lines shown) for orthographic views, per drafting convention ("show hidden lines for reference, never dimension them"). That's a reasonable default, not a rule-5 violation by itself, but a genuinely cluttered view (lots of internal features) may still need switching to HLR (`display_mode="hlr"`) — a judgment call per view, not something to automate blindly.
- **Rule 6** (datum/dimensioning scheme — feature relationship, manufacturability, reducing math for the machinist) — real GD&T/datum strategy, well beyond current automation. Coordinate dimensioning off arbitrary planes (what the pipeline does) is a reasonable default for a practice part; a part actually going to manufacturing needs a human to choose datums deliberately.
- **Rules 2, 3, 15** (ALL CAPS notes, notes placed near the feature and read horizontally, and definition-not-process notes like giving hole dimensions instead of writing "DRILL") — all apply the moment actual text NOTES get added to a drawing (via `InsertNote` or similar). Nothing in the current pipeline inserts notes, so these are dormant — but apply them the first time a note-adding task comes up, don't rediscover them then.

## 7. Session hygiene addendum for drawing work

Same standing rules as §4 apply to drawing documents too: don't leave a stale/broken drawing open when a fix requires starting over — `close_document(save=False)` the bad one before `create_drawing` again, rather than accumulating `Draw1`, `Draw2`, `Draw3`... across retries. When a SolidWorks hang forces a process restart (§5), the drawing-in-progress is lost by definition; regenerate it after relaunch rather than trying to resume a stale state.

## 8. LOOK AT THE EXPORTED PDF. Every time. No exceptions.

Added 2026-07-25 after shipping a drawing the user rightly called unacceptable. §5 already says the
pipeline's own report is not sufficient — this section exists because that warning was read and
then not acted on, so it is now a procedure rather than a caution.

`auto_layout_drawing` returned four placed views, one dedupe and one collision fixed, and every
`outline` sat inside its computed "usable" box. That report was accurate and the drawing was still
bad: the thickness dimension ran off the sheet, two views sat on the title block, a useless 10 mm
end-on view was included, and it carried exactly one dimension. None of that is visible in the
numbers the pipeline returns.

**So: after any drawing run, `export_document(format="PDF")` and actually Read the PDF.** It costs
one tool call and it is the only check that catches all of these at once.

Two specific traps behind that failure, both worth knowing before you start:

- **`auto_layout.py`'s usable box is the sheet minus a 12 mm margin with NO title-block
  reservation.** It will place views on the title block and report success. On this machine's
  Letter-portrait template the title block occupies roughly `x >= 0.060, y <= 0.055` (metres,
  origin bottom-left) — measure it off an exported PDF rather than trusting this number after a
  template change. Keep views above `y = 0.075`.
- **Don't ship a view that carries no information.** The default 4-view set includes a right-side
  view that, for a flat 10 mm-thick part, is a featureless sliver. Front + top + isometric was the
  right set here. Rule 4 (§6.3) is about choosing views deliberately, and that includes choosing
  *fewer*.

**Placing dimensions directly on the drawing works and is the reliable fallback** when the model
has no driving dimensions to import. Derive the model→sheet transform from the view: geometry spans
`outline` inset by a uniform ~4.35 mm border, and `sheet = view.pos + (model − model_bbox_centre) ×
scale`. Verify it by checking that the transform reproduces `pos` on both axes before placing
anything. Then `add_dimension_between` (spans, with `orientation` forced) and
`add_drawing_dimension` (single entities) both take explicit label coordinates, so you control
placement exactly. **Note the top view's vertical axis is Z, not Y** — using the front view's Y
centre for it silently puts the pick point off the geometry.

**Angular dimensions between two edges give the angle between the LINES, and you often cannot reach
the value on the source drawing.** A slope dimensioned 50° from a horizontal *reference* will come
out as 130° (or reflex 230°) when measured between the actual sloped edge and the actual horizontal
edge, because the reference line is not an edge. 130° is correct and constrains the same geometry.
Say so rather than adding a construction line to fake the source's number.

## 9. The validated hand-build recipe (use this, don't re-derive it)

Added 2026-07-28 after the MEGN324 Lab8 drawing, which the user judged "a good looking,
acceptable drawing for engineering, even in university." That drawing was built by hand, NOT by
`auto_layout.py`, because the part was simple and the bar was "perfect." For a simple part
(one or two features, under ~8 dimensions) prefer this sequence — it is faster than running the
pipeline and then repairing what it did.

**House style is non-negotiable and comes first** (a standing convention of this project):
NEVER caption an isometric view, and include an isometric ONLY if the sheet still has room after
the dimensioned orthographic views are placed.

### 9.1 Order of operations

1. **Read the model, don't look at the drawing.** `analyze_model(features)` then
   `analyze_model(sketch, name=...)` for exact profile coordinates. Hand-check the volume against
   the sketch geometry before drawing anything — on Lab8 this confirmed 18032 mm³ to 5 digits and
   proved the profile read was right.
2. **`create_drawing(model_path=...)`, then MEASURE the sheet.** Do not trust the C# comment that
   says A3; this machine's template renders **Letter portrait, 0.2159 × 0.2794 m**.
3. **Set the SHEET scale to match the view scale you intend**, via COM
   `sheet.SetScale(1.0, 2.0, False, False)`. Otherwise the title block's SCALE field lies (it read
   1:5 while the views were 1:2). `GetProperties2()` returns
   `[paperSize, template, scale1, scale2, firstAngle, width, height, ...]`, and `firstAngle == 0`
   confirms third-angle, which is what MEGN324 assumes.
4. **Turn OFF template auto-insert** before adding views:
   `SetUserPreferenceToggle(190, False)` and 189/308/309/402. See §8's COM gotchas memory.
5. **Set number formatting for metric:** `set_document_units(MMGS, decimals=1)` plus
   `SetUserPreferenceIntegerValue(15, 2)` (remove trailing zeros). Now `275` prints as `275` and
   `7.5` prints as `7.5`. Do NOT use `decimals=0` as a shortcut, it silently rounds 7.5 to 8.
6. **Add views with explicit `pos_x`/`pos_y` and `display_mode="hlr"`** for orthographics.
   Isometric gets `SetDisplayMode3(False, 3, False, True)` for shaded-with-edges — note mode
   **3 + Edges=True**, because mode 7 (`swSHADED_EDGES`) returns False and does nothing.
7. **Dimension, verify each value as you go, then export the PDF and LOOK at it** (§8).

### 9.2 The view→sheet transform, confirmed exact

`analyze_drawing(include_geometry=True)` returns each view's geometry in **model-scale metres,
centred on the view centroid**. So:

```
sheet_xy = view.pos + (model_xyz − model_bbox_centre) × view.scale
```

The reported `outline` is that geometry inset by a uniform **4.35 mm** border, which is how you
verify the transform before placing a single dimension. Front view maps model X→sheet x and
model Y→sheet y with **no flip**; the top view's vertical axis is **Z**, not Y.

Watch the frames — they are not all the same. Sheet *sketch* geometry
(`ISketchManager.CreateCenterLine`) is in model-scale coords and must be pre-multiplied by the
sheet scale, whereas dimension label positions and `IAnnotation.SetPosition` are in true sheet
metres.

### 9.3 View selection

Pick views deliberately (rule 4), and prefer **fewer**. For the flat Lab8 blade the answer was
front + top + isometric, and explicitly NOT the right-side view, which would have been a
featureless 30 × 3 sliver. The test is whether a view carries information no other view carries:
the top view survived only because it is the sole place the 3 mm thickness appears.

### 9.4 Dimensioning that survives review

- **Complete and non-redundant.** Give the overall plus one sub-dimension and let the rest follow
  (Lab8 shows 275 and 125, so 150 is implied and deliberately omitted). Count degrees of freedom
  per axis before placing: 30 / 15 / 7.5 was exactly three dims for three unknowns, not redundant.
- **A symmetric feature still needs its position stated.** Do not rely on a centerline to imply
  symmetry, and do not add a centerline for it — the user considers them clutter. Dimension the
  offset explicitly (the 7.5).
- **Place an awkward dimension where its two edges are close together, not where the label is
  convenient.** The 7.5 works because it sits below the tongue where both reference edges are a
  short extension line away; placing it left or right would have dragged an extension line 75 mm
  across the part.
- **`add_dimension_between` picks entities by point and will silently give you the wrong thing.**
  Picking a 1.25 mm stub next to a long parallel edge produced a **90° angular** dimension
  (`measured_m=1.5708`). Always read `measured_m` back and check it. Forcing
  `type1="VERTEX", type2="VERTEX"` on the two corners fixed it and is the robust way to dimension
  to a short step.
- **Repeated features get the `NX` prefix** (rule 14): `IDisplayDimension.SetText(1, "2X R")`
  turns a 5 mm radius into `2X R5`. Note the `R` goes in the prefix — the auto radius dim rendered
  as bare `5`.
- **A dimension across a tiny gap will be struck through by its own extension lines.** The 3 mm
  thickness across a 1.5 mm sheet gap was unreadable until the label was moved ~7 mm clear.

### 9.5 Verification before declaring done

Run all of these, not just the last one:
1. Read every dimension's value back through COM (`IDimension.GetSystemValue2("")`) and compare to
   the model. All seven matched on Lab8.
2. Confirm `IView.GetCenterLineCount() == 0` per view if you want no centerlines — `analyze_drawing`'s
   `center_marks` list does NOT cover centerlines.
3. Check view outlines are on-sheet and clear of the title block (`x >= 0.060, y <= 0.055` is the
   title block on this template), that no two overlap, and that each dimension label clears the
   geometry and the other labels.
4. **Export the PDF and read it**, then crop the fiddly bits with PyMuPDF at 600 dpi
   (`page.get_pixmap(clip=..., dpi=600)`). `page.get_drawings()` also gives every path with its
   dash pattern and exact mm coords, which is the fastest way to locate a stray line.
