# Filament Reference

Quick-reference table for common FDM filament materials.
All temperatures are starting points — actual values depend on specific
brand, colorant, and printer calibration. Always run temp towers for
new filament.

---

## Quick Reference Table

| Material    | Nozzle (°C) | Bed (°C) | Enclosure      | Abrasive | Moisture Sens. | Dry Temp / Time     |
|-------------|-------------|----------|----------------|----------|----------------|---------------------|
| PLA         | 190–220     | 45–65    | Not needed     | No       | Low            | 45°C / 4–6h         |
| PETG        | 220–250     | 70–90    | Beneficial     | No       | Medium         | 65°C / 4–6h         |
| ABS         | 230–260     | 100–110  | Required       | No       | Medium         | 80°C / 4h           |
| ASA         | 240–260     | 90–110   | Required       | No       | Medium         | 80°C / 4h           |
| TPU (95A)   | 210–240     | 30–60    | Not needed     | No       | Medium         | 65°C / 4h           |
| TPU (85A)   | 210–230     | 30–50    | Not needed     | No       | Medium         | 65°C / 4h           |
| Nylon PA6   | 240–260     | 70–90    | Required       | No       | Very high      | 80°C / 12h+         |
| Nylon PA12  | 240–260     | 70–90    | Required       | No       | High           | 80°C / 8–12h        |
| PC          | 270–310     | 100–120  | Required       | No       | High           | 80°C / 6–8h         |
| HIPS        | 230–245     | 100–115  | Required       | No       | Low            | 60°C / 4h           |
| PVA         | 185–200     | 60       | Not needed     | No       | Very high      | 45°C / 6h           |
| PA6-CF      | 250–280     | 70–100   | Required       | Yes      | Very high      | 80°C / 12h+         |
| PETG-CF     | 230–260     | 70–85    | Beneficial     | Yes      | Medium         | 65°C / 4–6h         |
| PAHT-CF     | 280–320     | 120–140  | Required       | Yes      | Very high      | 100°C / 12h+        |
| PLA-CF      | 200–230     | 50–65    | Not needed     | Yes      | Low            | 45°C / 4–6h         |
| Wood fill   | 190–220     | 45–65    | Not needed     | Yes      | Low-medium     | 45°C / 4h           |
| Metal fill  | 195–225     | 45–65    | Not needed     | Yes      | Low-medium     | 45°C / 4h           |
| Glow (PLA)  | 195–220     | 50–65    | Not needed     | Yes      | Low            | 45°C / 4h           |

---

## Detailed Notes Per Material

### PLA
- Most forgiving material. Good starting point for new printers.
- Failure modes: heat creep (direct drive with inadequate cooling), brittle
  under UV/heat exposure long-term, elephant foot if first layer too hot.
- Adhesion: PEI spring steel, glass with glue stick, textured PEI.
- Max service temp: ~50–60°C (not suitable for car interiors).
- Moisture: low sensitivity, but extended humid storage degrades surface
  quality and causes popping sounds during extrusion.

### PETG
- Second-most popular. Good strength/temperature balance.
- Failure modes: stringing (high ooze — needs higher retraction vs PLA,
  lower print temp), layer adhesion issues if too cold, sticks too well
  to PEI (use release agent: glue stick or hairspray on PEI).
- Adhesion: glue stick on PEI, textured PEI, glass. Do NOT print PETG
  directly on bare smooth PEI — it can tear the coating.
- Moisture: pops/bubbles when wet. Dry if stored >2 weeks unsealed.
- Bowden setups: increase retraction to 4–6mm. Direct drive: 0.5–1.5mm.

### ABS
- High strength, machinable, acetone-smoothable.
- Failure modes: warping (enclosure required, draft shield helps), layer
  cracking/delamination (enclosure temp too low), fumes (ventilation required).
- Adhesion: ABS slurry (ABS dissolved in acetone), PEI at 100–110°C.
- Enclosure target: 45–50°C chamber for large parts.
- Fumes: print in ventilated area or use HEPA + activated carbon filtration.

### ASA
- ABS alternative with better UV and weather resistance.
- Similar processing to ABS but slightly more forgiving on warping.
- Preferred over ABS for outdoor applications.
- Same enclosure, adhesion, and fume considerations as ABS.

### TPU / TPE (Flexible)
- Shore A 95: semiflex, printable on Bowden with care.
- Shore A 85 and below: direct drive only — Bowden systems cannot
  push flexible filament reliably.
- Failure modes: buckling in Bowden tubes, stringing (avoid retractions
  or use minimal retraction), blobs from slow speeds.
- Print slowly: 20–30mm/s for outer walls on direct drive.
- No fan required for good layer adhesion; light cooling for bridging.
- Adhesion: PEI, textured PEI, blue tape.

### Nylon (PA6 / PA12)
- High mechanical strength, impact resistance, slight flexibility.
- Failure modes: warping (enclosure + brim required), delamination if
  wet (print immediately after drying), poor adhesion.
- Must be printed immediately after drying. PA6 absorbs moisture within
  hours in humid environments — use dry box during printing.
- PA12 is less moisture-sensitive than PA6 but still needs drying.
- Adhesion: Magigoo PA, PVA glue stick, garolite.
- Nozzle: standard brass is fine; hardened steel for CF variants only.

### PC (Polycarbonate)
- Highest heat resistance (HDT ~130°C), very high strength.
- Requires high-temp hotend (all-metal, no PTFE above heatbreak).
- Failure modes: severe warping (large enclosure needed), poor layer
  adhesion at lower temps, moisture bubbling.
- Adhesion: PEI at 110°C+, PC-specific adhesives.
- Nozzle: brass is fine for pure PC, hardened for PC-CF.

### HIPS
- Soluble in limonene — used as ABS support material.
- Can also be used as standalone structural material (similar to ABS).
- Requires same enclosure and conditions as ABS.

### PVA
- Soluble in water — used as PLA support material.
- Extremely moisture-sensitive. Store in sealed container with desiccant.
  Wet PVA becomes sticky and unusable in days.
- Print at low temps. Prone to jamming if run too hot.

### CF / GF Composite Materials (PA6-CF, PETG-CF, PAHT-CF, PLA-CF, etc.)

⚠️ **Nozzle requirement**: All CF and GF variants are highly abrasive.
Brass nozzles wear within a few hundred grams. Use hardened steel (e.g.,
Bondtech CHT hardened, E3D Revo Obxidian) or ruby-tipped nozzles.

- PA6-CF, PAHT-CF: same moisture rules as base Nylon. Dry aggressively
  and use dry box during printing. Very stiff, excellent strength-to-weight.
- PETG-CF: easier than PA variants. Still needs hardened nozzle.
- PAHT-CF: requires high-temp all-metal hotend, large enclosure, very
  slow cooling. Intended for engineering applications.
- PLA-CF: easiest CF material. Still abrasive — hardened nozzle required.
- Surface finish: matte, no layer line visibility — often no post-processing needed.

### Fill Materials (Wood, Metal, Glow)

- All are abrasive. Use hardened nozzle.
- Wood fill: use larger nozzle (0.4mm minimum, 0.6mm preferred) —
  particles can clog smaller nozzles. No fan needed for natural wood look.
- Metal fill: heavy — bowden tension and extruder grip may need adjustment.
  Post-process with sanding and polishing to reveal metal surface.
- Glow: fine aluminate particles are abrasive. Print in dark environment
  to preview glow effect.

---

## Adhesion Surface Compatibility

| Surface         | PLA | PETG | ABS/ASA | Nylon | PC  | TPU |
|-----------------|-----|------|---------|-------|-----|-----|
| PEI smooth      | ✓   | ⚠️*  | ✓       | ✗     | ✓   | ✓   |
| PEI textured    | ✓   | ✓    | ✓       | ✗     | ✓   | ✓   |
| Glass + glue    | ✓   | ✓    | ✓       | ✗     | ✗   | ✓   |
| Garolite        | ✗   | ✗    | ✗       | ✓     | ✗   | ✗   |
| PC sheet        | ✗   | ✗    | ✗       | ✗     | ✓   | ✗   |
| Blue tape       | ✓   | ✗    | ✗       | ✗     | ✗   | ✓   |

⚠️* PETG can bond too strongly to smooth PEI and damage the coating.
Always use release agent (glue stick or hairspray) with PETG on smooth PEI.
