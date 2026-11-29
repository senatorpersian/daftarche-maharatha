# Klipper Section Reference

Quick reference for common printer.cfg sections.
Minimum Klipper version noted where a feature was added post-2023-01.
For full documentation: https://www.klipper3d.org/Config_Reference.html

---

## Section Dependency Order

Klipper loads sections in dependency order. If a section references
another, that section must be defined first (or Klipper errors on startup).

Typical load order:
```
[mcu] → [printer] → [stepper_*] → [extruder] → [heater_bed]
→ [probe] → [bed_mesh] → [safe_z_home] or [homing_override]
→ [fan] variants → [display] → macros
```

---

## [mcu]

```ini
[mcu]
serial: /dev/serial/by-id/usb-Klipper_stm32f446xx_XXXXXXXX-if00
# Find with: ls /dev/serial/by-id/
# For CAN bus MCU:
# canbus_uuid: <uuid>  # Find with: ~/klippy-env/bin/python ~/klipper/scripts/canbus_query.py can0
```

Required fields: `serial` or `canbus_uuid`

---

## [printer]

```ini
[printer]
kinematics: corexy          # cartesian | corexy | delta | corexz
max_velocity: 300           # mm/s — conservative start
max_accel: 3000             # mm/s² — tune after input shaper
max_z_velocity: 15          # mm/s — lead screw dependent
max_z_accel: 350
square_corner_velocity: 5.0 # default 5.0, lower for benchy-style testing
```

---

## [stepper_x] / [stepper_y] / [stepper_z]

```ini
[stepper_x]
step_pin: PF13
dir_pin: PF12               # Add ! to invert direction
enable_pin: !PF14
microsteps: 16
rotation_distance: 40       # For 2mm pitch, 20-tooth pulley: 20*2=40
                            # For lead screws: pitch * starts (e.g. T8: 8mm/rev)
endstop_pin: PG6            # or probe:z_virtual_endstop for Z
position_endstop: 0
position_max: 350
homing_speed: 50
```

### rotation_distance calculation from E-steps (Marlin migration)

```
rotation_distance = <full_steps_per_rotation> * <microsteps> / <steps_per_mm>
# Example: 200 steps/rev, 16 microsteps, 80 steps/mm
rotation_distance = 200 * 16 / 80 = 40
```

---

## [extruder]

```ini
[extruder]
step_pin: PE2
dir_pin: PE3
enable_pin: !PD4
microsteps: 16
rotation_distance: 22.6789511  # Start here, calibrate with e-step test
gear_ratio: 50:17              # For BMG/Orbiter/Galileo — check your extruder spec
nozzle_diameter: 0.4
filament_diameter: 1.750
heater_pin: PA2
sensor_type: ATC Semitec 104GT-2  # Must match physical thermistor
sensor_pin: PF4
min_temp: 0
max_temp: 280
min_extrude_temp: 170
max_extrude_only_distance: 101  # Raise for Bowden systems (100+ mm)
pressure_advance: 0.045         # Start: 0.0, tune with PA tower
pressure_advance_smooth_time: 0.04
```

### Common sensor_type values

| Thermistor | sensor_type value |
|------------|-----------------|
| Stock Creality / many budget printers | `EPCOS 100K B57560G104F` |
| E3D V6 / Revo | `ATC Semitec 104GT-2` |
| Slice Engineering Mosquito | `Slice Engineering 450` |
| PT1000 (high temp) | `PT1000` |
| PT100 (with amplifier) | `AD8495` |
| Bambu hotend | `Generic 3950` |
| Trianglelab Dragon/Rapido | `ATC Semitec 104NT-4-R025H42G` |

⚠️ Wrong sensor_type = incorrect temperature reading = thermal runaway risk.
Confirm by checking manufacturer specs or measuring resistance at room temp.

### Pressure Advance tuning

1. Set `pressure_advance: 0.0` in config
2. Run PA tower: `TUNING_TOWER COMMAND=SET_PRESSURE_ADVANCE PARAMETER=ADVANCE START=0 FACTOR=.005`
3. Print at moderate speed (80–100mm/s) with 200%+ flow for visibility
4. Measure at the layer where corners look sharpest without bulging
5. Formula: `PA = START + FACTOR * layer_height_from_bottom`
6. Set value, run `SAVE_CONFIG`

---

## [heater_bed]

```ini
[heater_bed]
heater_pin: PA3
sensor_type: Generic 3950    # NTC 100K common for bed thermistors
sensor_pin: PF3
min_temp: 0
max_temp: 130
```

⚠️ At >150W bed power, verify connector and wiring current ratings.
Standard JST or Dupont connectors are not rated for 10A+.

---

## [probe] — BLTouch / CRTouch

```ini
[bltouch]
sensor_pin: ^PB7            # ^ = enable pull-up
control_pin: PB6
x_offset: -44               # Distance from nozzle tip to probe in X
y_offset: -10               # Distance from nozzle tip to probe in Y
z_offset: 0                 # Set via PROBE_CALIBRATE, then SAVE_CONFIG
speed: 5
samples: 3
sample_retract_dist: 3.0
lift_speed: 40
samples_result: median
samples_tolerance: 0.010
samples_tolerance_retries: 3
```

---

## [probe] — Inductive (NPN, normally open)

```ini
[probe]
pin: ^!PB7                  # ^ = pull-up, ! = invert (NPN requires !)
x_offset: 0
y_offset: 25
z_offset: 0
speed: 5
samples: 3
```

Note: PNP (normally closed) probes do NOT need `!` inversion.

---

## [bed_mesh]

```ini
[bed_mesh]
speed: 120
horizontal_move_z: 5
mesh_min: 35, 35            # First reachable point with probe offset
mesh_max: 315, 315          # Last reachable point with probe offset
probe_count: 5, 5           # 5x5 = 25 points, good balance
algorithm: bicubic          # bicubic for >3x3, lagrange for 3x3
```

---

## [safe_z_home]

```ini
[safe_z_home]
home_xy_position: 175, 175  # Center of bed, adjusted for probe offset
speed: 50
z_hop: 15
z_hop_speed: 15
```

---

## [input_shaper]

```ini
[input_shaper]
shaper_freq_x: 62.4         # Set from SHAPER_CALIBRATE result
shaper_freq_y: 45.2
shaper_type: mzv            # mzv = good balance, ei = higher accel
```

### Shaper selection guide

| Shaper | Vibration reduction | Max accel | Use case |
|--------|--------------------|-----------|---------  |
| ZV | Low | Very high | Rigid printers, not recommended |
| MZV | Good | High | Best default choice |
| EI | Better | Medium | When MZV leaves residual ringing |
| 2HUMP_EI | Best | Lower | Problematic resonances, ~150Hz+ |
| 3HUMP_EI | Highest | Very low | Rarely needed |

### ADXL345 input shaper measurement workflow

```bash
# 1. Verify accelerometer
ACCELEROMETER_QUERY

# 2. Run test (do X first, then Y)
TEST_RESONANCES AXIS=X
TEST_RESONANCES AXIS=Y

# 3. Generate shaper recommendation
~/klipper/scripts/calibrate_shaper.py /tmp/resonances_x_*.csv -o /tmp/shaper_calibrate_x.png
~/klipper/scripts/calibrate_shaper.py /tmp/resonances_y_*.csv -o /tmp/shaper_calibrate_y.png

# 4. Or use auto-calibrate (Klipper >= 2023-04)
SHAPER_CALIBRATE
```

Interpreting the resonance graph:
- X-axis: frequency (Hz) — look for the primary peak
- Y-axis: vibration amplitude — higher = worse resonance
- Multiple peaks = complex resonance, may need 2HUMP_EI
- Very low frequency peak (<20Hz) = mechanical looseness, not a shaper issue

---

## TMC Stepper Driver Sections

### [tmc2209 stepper_x] (UART)

```ini
[tmc2209 stepper_x]
uart_pin: PC4
interpolate: false          # true = 256 microstep interpolation (smoother)
run_current: 0.8            # Amps RMS — keep below 80% of motor rated current
stealthchop_threshold: 0    # 0 = spreadcycle always (better for fast motion)
                            # 999999 = stealthchop always (quieter, slower)
diag_pin: PG6               # For sensorless homing — optional
driver_SGTHRS: 255          # Sensorless sensitivity — tune if using diag_pin
```

### [tmc5160 stepper_x] (SPI)

```ini
[tmc5160 stepper_x]
cs_pin: PC4
spi_software_mosi_pin: PE14
spi_software_miso_pin: PE13
spi_software_sclk_pin: PE12
interpolate: false
run_current: 1.2
sense_resistor: 0.075       # 0.075 for 5160, 0.11 for 2209
stealthchop_threshold: 0
```

⚠️ run_current above 80% of motor rated RMS current causes overheating.
Typical NEMA17 (1.5–2A rated) → max run_current 1.2–1.6A.

---

## Fan Sections

```ini
[fan]                          # Part cooling fan (controlled by slicer M106/M107)
pin: PA8

[heater_fan hotend_fan]        # Always-on when hotend above threshold
pin: PE5
heater: extruder
heater_temp: 50.0
fan_speed: 1.0

[controller_fan electronics_fan]  # Runs when any stepper is active
pin: PD12
stepper: stepper_x, stepper_y
```

---

## Macro Patterns

### PRINT_START (slicer passes variables)

```ini
[gcode_macro PRINT_START]
gcode:
    {% set BED_TEMP = params.BED|default(60)|float %}
    {% set EXTRUDER_TEMP = params.EXTRUDER|default(200)|float %}

    M140 S{BED_TEMP}           # Start bed heating (non-blocking)
    M109 S150                   # Wait for hotend at safe temp (not print temp)
    G28                         # Home all axes
    BED_MESH_CALIBRATE          # Run mesh (or load saved: BED_MESH_PROFILE LOAD=default)
    M190 S{BED_TEMP}           # Wait for bed temp
    M109 S{EXTRUDER_TEMP}      # Wait for hotend to reach print temp
    G92 E0                      # Reset extruder position
```

Slicer start G-code to pass variables (OrcaSlicer/PrusaSlicer):
```
PRINT_START BED=[first_layer_bed_temperature] EXTRUDER=[nozzle_temperature_initial_layer]
```

### PRINT_END

```ini
[gcode_macro PRINT_END]
gcode:
    SAVE_GCODE_STATE NAME=STATE_PRINT_END
    M400                        # Wait for moves to finish
    G92 E0                      # Reset extruder
    G1 E-5 F3600               # Retract filament
    G91                         # Relative positioning
    G0 Z5 F3600                 # Raise Z
    G90                         # Absolute positioning
    G0 X{printer.toolhead.axis_maximum.x / 2} Y{printer.toolhead.axis_maximum.y - 10} F9000
    M107                        # Fan off
    M104 S0                     # Hotend off
    M140 S0                     # Bed off
    M84                         # Steppers off
    RESTORE_GCODE_STATE NAME=STATE_PRINT_END
```
