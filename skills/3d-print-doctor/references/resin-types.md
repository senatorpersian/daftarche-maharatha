# Resin Types Reference

Quick-reference for MSLA/DLP resin types.
Exposure times are starting ranges only — always calibrate with a
resin exposure matrix (REM) or Ameralabs Town print for your specific
printer-resin combination.

---

## Wavelength Compatibility

| Wavelength | Compatible Resin Types |
|------------|----------------------|
| 405nm      | Most resins (universal) |
| 385nm      | Some engineering/dental resins, some standard resins |
| Both       | Most quality resins are formulated for both |

When recommending or diagnosing: always confirm printer UV wavelength.
Running a 385nm-only resin on a 405nm printer causes undercuring.

---

## Resin Types Overview

### Standard Resin

**Properties**: Rigid, brittle, low impact resistance.
**Best for**: Miniatures, figurines, display models, non-functional parts.
**Exposure**: Typically 1–3s normal / 30–60s bottom (405nm, 2K LCD).
Faster printers (mono LCD) run 0.5–2s.
**Wash**: IPA or resin wash solution, 3–5 min.
**UV cure**: 2 min each side at 405nm, room temp.
**Gotchas**: Brittle — don't drop cured prints. Shrinkage causes warping
on large flat parts if supports are wrong. Cheap standard resins have
high pigment settling — stir before every session.

---

### ABS-Like Resin

**Properties**: Tougher than standard, moderate impact resistance, less
brittle. Closest resin equivalent to FDM ABS in terms of handling.
**Best for**: Functional prototypes, enclosures, mechanical parts that
don't need high flex.
**Exposure**: Typically 1.5–3s normal / 35–70s bottom (405nm, mono LCD).
**Wash**: IPA, 3–5 min.
**UV cure**: 3–5 min, slightly elevated temp (30–40°C) improves results.
**Gotchas**: More sensitive to overcuring than standard resin — overcured
ABS-like becomes brittle. Dial back exposure if parts are cracking.

---

### Tough / Engineering Resin

**Properties**: High impact resistance, good tensile strength, some
flexibility. Designed for functional parts under load.
**Examples**: Siraya Tech Blu, Liqcreate Strong-X, Phrozen TR250LF.
**Best for**: Snap fits, living hinges, functional mechanical parts,
tools, jigs.
**Exposure**: Often requires longer exposure than standard (higher
photoinitiator requirements). Follow manufacturer starting point.
**Wash**: Dedicated resin wash or IPA (check manufacturer — some tough
resins degrade in pure IPA).
**UV cure**: Longer cure time than standard (5–10 min), elevated temp
(40–60°C) strongly recommended for full mechanical properties.
**Gotchas**: Post-cure temperature matters significantly. Undercured tough
resin never reaches rated properties. Some formulations require specific
wavelength for full cure.

---

### Flexible / Rubber-Like Resin

**Properties**: Shore A 40–80 depending on formulation. Compressible,
returns to shape.
**Best for**: Gaskets, grips, damping elements, wearable parts.
**Exposure**: Typically shorter than standard — flexible resins can
overcure to rigid. Test carefully.
**Wash**: IPA, short wash (2–3 min) — prolonged IPA exposure degrades
flexible resin.
**UV cure**: Short cure, avoid heat (increases rigidity).
**Gotchas**: Harder to support (soft material deforms under support
weight). Layer separation is common if exposure is too low. Not
compatible with all printers — check FEP release force capability.
Cleaning is harder due to tackiness.
**Mix ratios**: Some users blend flexible + standard (e.g., 30/70) to
tune stiffness.

---

### Water-Washable Resin

**Properties**: Standard mechanical properties, washes with water instead
of IPA.
**Best for**: Users without good ventilation for IPA wash, or wanting
simplified workflow.
**Exposure**: Similar to standard resin.
**Wash**: Warm water, 2–5 min. Use a dedicated wash container — do not
pour resin-contaminated water down the drain (cure first).
**UV cure**: Same as standard.
**Gotchas**: Higher moisture sensitivity before curing — absorbs humidity.
Do not leave uncured parts sitting. Water-washed prints are sometimes
slightly more brittle than IPA-washed equivalent. Some formulations leave
white residue if rinsed too long.

---

### High-Temp Resin

**Properties**: Post-cure HDT (Heat Deflection Temperature) of 150–250°C
depending on formulation.
**Best for**: Injection mold masters, casting patterns, automotive
applications, anything exposed to heat.
**Exposure**: Often requires longer exposure and specific cure protocol.
**UV cure**: Critical — must follow manufacturer protocol exactly (temp,
time, wavelength). Under-cured high-temp resin does not achieve rated HDT.
**Gotchas**: Very brittle before and sometimes after cure. Not suitable for
impact loading. Some formulations are sensitive to humidity during printing
(bubble formation). Expensive per liter.

---

### Castable Resin

**Properties**: Burns out cleanly for investment casting (jewelry, dental
casting). Very low ash content.
**Best for**: Lost-wax casting masters.
**Exposure**: Standard to slightly longer.
**Burnout protocol**: Specific ramp rates required — consult manufacturer
burnout schedule.
**Gotchas**: Not intended for use as structural printed part — focused
on dimensional accuracy and clean burnout. Requires proper casting
equipment for the downstream process.

---

### Dental / Medical-Grade Resin

**Properties**: Biocompatible (ISO 10993 certified variants), various
mechanical grades (models, surgical guides, splints).
**Best for**: Dental models, surgical guides, medical devices (with
appropriate certification).
**Exposure**: Strictly per manufacturer — certification may be void if
exposure protocol is not followed exactly.
**Gotchas**: Biocompatibility is tied to the specific batch and cure
protocol. Substituting exposure times invalidates biocompatibility claims.
Requires certified wash equipment for medical use.

---

## Resin Exposure Calibration

### Starting Points by Printer Type

These are rough starting points. Always run a calibration print first.

| Printer LCD Type  | Normal Exp. (s) | Bottom Exp. (s) | Bottom Layers |
|-------------------|-----------------|-----------------|---------------|
| Mono LCD (fast)   | 1.5–3           | 25–45           | 4–6           |
| Mono LCD (std)    | 2–4             | 35–60           | 4–6           |
| RGB LCD (older)   | 6–12            | 60–90           | 6–8           |
| DLP (405nm)       | 1–3             | 20–40           | 4–6           |

### Calibration Prints

**Ameralabs Town**: Industry standard. Prints in ~15 min. Tests
dimensional accuracy, thin walls, detailed features, elephant foot.
Recommended for all new printer-resin combinations.

**Resin Exposure Matrix (REM)**: Prints multiple exposure variations
in one plate. Fastest way to find optimal range.

### Diagnosing by Result

| Symptom | Likely cause |
|---------|-------------|
| Print not sticking to plate | Bottom exposure too low, Z offset too high, plate not adhesive enough |
| FEP tear / print stuck to FEP | Bottom exposure too high, lift speed too slow, FEP old/cloudy |
| Blurry details | Overcure (bleed), anti-aliasing off, FEP cloudy |
| Layer separation mid-print | Normal exposure too low, ambient temp too cold (<18°C) |
| Elephant foot | Bottom exposure too high, first layers overexposed |
| Support failures | Support tip diameter too small, exposure too low, lift speed too high |
| Bubbles / foam in resin | Resin not mixed, air introduced during pour |
| White residue after wash | IPA saturated (replace wash solution), wash too long |

---

## Storage and Handling

| Aspect | Guideline |
|--------|-----------|
| Storage temp | 10–25°C, away from UV and sunlight |
| Container | Original opaque bottle or UV-blocking storage |
| Shelf life (sealed) | 12–24 months typical |
| Shelf life (opened) | 3–6 months, depends on pigment settling |
| Mixing before use | Always stir for 2–3 min before printing |
| Pigment settling | Higher-pigment colors settle faster (black, red, opaque) |
| Leftover resin | Filter back into bottle through mesh, do not pour onto FEP |
| Disposal | Cure fully under UV before disposal. Never pour liquid resin into drain |
