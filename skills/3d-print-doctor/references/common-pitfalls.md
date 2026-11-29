# Common Pitfalls

Known failure patterns for FDM printing, resin printing, and Klipper
configuration. Organized by symptom. Use this reference when diagnosing
problems and when validating configs.

---

## FDM Print Failures

### Stringing / Oozing

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Retraction too low | Visible strings on all travel moves | Increase retraction distance (Bowden: 4–7mm, Direct: 0.5–1.5mm) |
| Temperature too high | Strings are thin and wispy | Decrease temp in 5°C steps |
| Travel speed too slow | Strings are thick / blobby | Increase travel speed (200mm/s+) |
| Combing off | Strings cross open areas | Enable combing (avoids crossing perimeters) |
| Wet filament | Popping sounds, inconsistent extrusion + strings | Dry filament (65–80°C depending on material) |
| Pressure advance not tuned | Blobs at start of line, strings at end | Tune PA tower |

PETG-specific: higher natural ooze than PLA. Use lower temps than expected
and rely more on combing than retraction to avoid retracts causing jams.

---

### Warping

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Bed temp too low | Corners lift during print | Increase bed temp; add brim |
| No enclosure (ABS/ASA/Nylon) | Warping on large parts, layer cracking | Add enclosure, target 45–50°C chamber |
| Drafts | Warping worse near fan or door | Seal enclosure, move printer |
| First layer too thin | Parts detach mid-print | Increase first layer height, lower Z offset slightly |
| Insufficient adhesion surface | Parts slide off | Use correct surface: PEI for PLA, Garolite for Nylon |
| Part geometry | Thin tall features, sharp corners | Add mouse ears, use draft shield |

---

### Under-Extrusion

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Heat creep | Inconsistent extrusion that gets worse over time | Check hotend cooling fan, replace PTFE in heatbreak if Bowden, switch to all-metal |
| Partial clog | Grinding sound, filament dust in extruder | Cold pull, needle cleaning, nozzle replacement |
| Extruder grip | Slipping, filament dust at extruder | Tension spring adjustment, clean gear, check for wear |
| rotation_distance wrong | Consistent under-extrusion | Calibrate E-steps → rotation_distance |
| Print speed too high | Skips at high speed only | Reduce speed or increase temp |
| Flow rate too low | Thin walls, gaps in infill | Calibrate flow / extrusion multiplier |
| Wet filament | Popping, pitting, weak extrusion | Dry filament |

---

### Over-Extrusion

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Flow rate too high | Blobs, rough surface, seam bulge | Reduce flow rate / extrusion multiplier |
| rotation_distance too low | Consistent over-extrusion everywhere | Calibrate E-steps → rotation_distance |
| Pressure advance too low | Blobs at corners, thick seam | Tune PA tower |
| Temperature too high | Excess ooze, elephant foot | Reduce temp in 5°C steps |

---

### Layer Shifting

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Belts too loose | Shifting increases with speed | Tension belts (110–130Hz typical for CoreXY) |
| Stepper current too low | Shifting under load | Increase run_current (stay below 80% rated) |
| Print speed too high | Shifting at corners | Reduce speed or increase current |
| Pulley set screw loose | Intermittent shifts | Check and tighten all pulley set screws |
| Thermal shutdown | Shifting after long print, driver hot | Add cooling to electronics, reduce current |
| Mechanical obstruction | Single large shift event | Check for cables snagging, inspect motion path |

---

### Ghosting / Ringing

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Resonance (most common) | Ripples after corners, symmetric pattern | Run input shaper calibration |
| Belts too loose | Ringing + asymmetric | Tension belts first, then re-run input shaper |
| Loose frame joints | Ringing worse with speed | Check all frame screws, extrusion joints |
| max_accel too high | Ringing with correct shaper | Reduce max_accel to shaper-recommended value |
| Print speed too high | Ringing at certain speed | Reduce outer wall speed |

---

### Z-Banding

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Lead screw not straight | Regular banding every mm | Replace lead screw, use flexible coupler |
| Coupler misalignment | Banding at stepper rotation frequency | Align coupler, check motor mount |
| Lead screw wobble | Banding pattern matches lead pitch | Reduce lead screw coupler preload |
| Z stepper current issue | Inconsistent Z movement | Check current, check driver |
| Inconsistent extrusion | Banding only in X/Y | See under-extrusion causes |

---

### First Layer Problems

| Root Cause | Diagnosis | Fix |
|-----------|-----------|-----|
| Z offset too high | Lines not squished, poor adhesion | Lower Z offset (decrease value, closer to bed) |
| Z offset too low | Lines squish together, nozzle drags | Raise Z offset |
| Bed not level/trammed | Z varies across bed | Re-tram, run bed mesh |
| Bed temp too low | Edge lifting, first layers not sticking | Increase bed temp, let bed soak for 5–10 min |
| Print speed too fast | Lines separate, poor adhesion | Slow first layer to 20–30mm/s |

---

### Elephant Foot (FDM)

| Root Cause | Fix |
|-----------|-----|
| First layers overextruded / squished too much | Raise Z offset slightly |
| Bed temp too high on first layers | Enable "first layer speed" reduction |
| Elephant foot compensation not set | Enable in slicer (0.1–0.2mm typical) |

---

## Resin Print Failures

### Print Not Sticking to Build Plate

| Root Cause | Fix |
|-----------|-----|
| Bottom exposure too low | Increase bottom exposure time in 5s steps |
| Z offset too high (FEP gap too large) | Lower build plate Z offset |
| Plate surface worn | Sand with 400-grit in X pattern |
| Resin too cold (<18°C) | Warm resin and room to 20–25°C |
| FEP too tight | Check FEP tension — loose is better than too tight |
| Resin not mixed | Stir thoroughly before each session |

---

### Print Stuck to FEP Instead of Plate

| Root Cause | Fix |
|-----------|-----|
| Bottom exposure too high | Reduce bottom exposure |
| FEP suction too strong | Increase lift speed, check FEP is not overly tight |
| Z offset too low | Raise Z offset |
| FEP damaged / cloudy | Replace FEP |
| Lift speed too slow | Increase initial lift speed |

---

### Layer Separation Mid-Print

| Root Cause | Fix |
|-----------|-----|
| Normal exposure too low | Increase exposure in 0.5s steps |
| Ambient temp too low | Print in warmer environment (>20°C) |
| Layer height too large | Reduce layer height — 0.05mm safer than 0.1mm for critical parts |
| Resin degraded | Check shelf life, check for separation/clumping in bottle |

---

### Support Failures

| Root Cause | Fix |
|-----------|-----|
| Support tip diameter too small | Increase tip diameter (0.4–0.6mm for most resins) |
| Lift speed too high | Reduce lift speed — supports are thinner and tear more easily |
| Exposure too low | Increase normal exposure |
| Island not detected | Re-slice with island detection enabled |
| Hollow print with no drain holes | Add drain holes to prevent suction |

---

### Blurry Details / Overbleed

| Root Cause | Fix |
|-----------|-----|
| Exposure too long | Reduce exposure in small steps |
| FEP cloudy | Replace FEP — cloudy FEP scatters UV and blooms details |
| Anti-aliasing off | Enable anti-aliasing and grey levels in slicer |
| Light source hotspot | Run exposure matrix — hotspots cause regional overexposure |

---

## Klipper Configuration Pitfalls

### Deprecated / Wrong Syntax

| Wrong | Correct | Notes |
|-------|---------|-------|
| `step_distance: 0.0125` | `rotation_distance: 40` | step_distance removed ~2021 |
| `[endstop_phase]` | Remove or use `[force_move]` | Legacy section |
| Direct TMC pin definitions | Use `[tmc2209 stepper_x]` sections | Inline TMC config deprecated |
| `position_min` negative without `[safe_z_home]` | Add `[safe_z_home]` or `[homing_override]` | Z min without homing override causes errors |

---

### Thermistor Mismatches

Most common wrong thermistor assignments:

| Symptom | Cause |
|---------|-------|
| Temperature reads 20–50°C too high | Higher-resistance thermistor used, lower profile assigned |
| Temperature reads too low / runaway | Lower-resistance thermistor used, higher profile assigned |
| "Heating timeout" on startup | Wrong sensor type, max_temp set too low for chosen sensor |

Always verify: resistance at room temp (~25°C). Most NTC 100K thermistors
read ~100kΩ at 25°C. Measure with multimeter if unsure.

---

### Pressure Advance Wrong Value

| Symptom | PA value direction |
|---------|--------------------|
| Blobs at corners, thick seam | PA too low, increase |
| Ringing/artifacts at layer start | PA too high, decrease |
| Gaps at layer start | PA too high |
| Visible corner rounding | PA too low |

PA range by setup:
- Direct drive, standard hotend: 0.02–0.08
- Bowden, long tube: 0.3–0.8
- Volcano / high-flow hotend: 0.01–0.04

---

### Input Shaper: Common Errors

| Error | Cause |
|-------|-------|
| Shaper doesn't reduce ringing | Loose belt or frame joint — mechanical fix first |
| Resonance graph shows no clear peak | Accelerometer wiring issue or loose mounting |
| Two peaks close together | Two different resonance sources — check both X and Y motion paths |
| Recommended accel very low (<2000) | Significant mechanical issue; shaper cannot compensate for loose mechanics |

---

### Sensorless Homing Not Working

Common issues:
- `diag_pin` not set correctly (check pin name and `^!` pull-up/invert)
- `driver_SGTHRS` too low (triggers immediately) or too high (never triggers)
- Stealthchop must be disabled for sensorless to work
  (`stealthchop_threshold: 0`)
- Speed too low — sensorless requires ~40–60mm/s minimum to generate
  sufficient back-EMF
- Homing in wrong direction — check endstop position config

---

### Bed Mesh Not Applied

Mesh must be loaded in PRINT_START macro, not just calibrated.
```ini
# In PRINT_START:
BED_MESH_PROFILE LOAD=default   # Load saved mesh
# OR
BED_MESH_CALIBRATE              # Re-probe before every print
```

Common mistake: running `BED_MESH_CALIBRATE` but not calling
`BED_MESH_PROFILE LOAD` — mesh is measured but never activated.

---

## Maintenance Pitfalls

### Nozzle Replacement

- Always heat nozzle to print temp before removing — cold removal risks
  stripping threads
- Tighten nozzle with hotend at temp — thermal expansion means a cold-
  tightened nozzle may loosen and leak when hot
- Torque: hand-tight + 1/4 turn. Do not over-torque brass nozzles.

### PTFE Tube

- Do not reuse a cut PTFE tube end — rough cut creates a gap where
  molten plastic collects and carbonizes
- PTFE degrades above 240°C. For ABS, ASA, PC, Nylon: use all-metal
  heatbreak or Capricorn XS at minimum
- Gap between tube end and nozzle = jam location. Tube must seat
  against nozzle with no gap.

### Belt Tension

- Overtightening belts causes premature bearing wear and can bow the
  X gantry
- Correct tension: 110–130Hz on a ~150mm free span (printer-specific)
  Measure with a phone app (Gates Carbon Drive, or Spectroid)
- After tensioning: re-run input shaper — resonance frequency changes

### Lubrication

Never lubricate:
- Rubber belts
- Print surface / build plate
- Extruder gears (attracts filament dust)
- TMC driver chips

Use only:
- Linear rails: thick grease (Superlube PTFE grease, Mobilux EP2)
- Lead screws: thick grease (not oil — oil slings off)
- Linear smooth rods: light machine oil
- Z coupler: none (flexible couplers don't need lubrication)
