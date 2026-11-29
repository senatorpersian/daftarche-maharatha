# Arduino Setup Notes — DEV KIT B specific

## Required tooling

- **arduino-cli** ≥ 1.0 (any recent version) — driven by `esp32-arduino-development` skill
- **arduino-esp32 core** ≥ **3.2.0** — older versions don't include ESP32-P4 support at all. Currently tested with **3.3.8**.
- **Python** for any pre/post-build scripts (only if user adds them — not required by default)

## Required Arduino libraries (vendored in this skill)

See `libraries/MANIFEST.md` for exact versions and provenance. The skill syncs
these into the user's `../libraries/` folder. **Do not install the public
Arduino registry versions** — Waveshare ships customized variants:

- `displays` — bundled by Waveshare; not on Arduino registry.
- `GFX_Library_for_Arduino` — 1.6.0 (matches Waveshare bundle).
- `lvgl` — 9.3.0 (the `lv_conf.h` is project-local, not in the lib).

## Mandatory FQBN options

These cannot be omitted without breaking the build:

- `PSRAM=enabled` — the Display layer requires PSRAM for LVGL draw buffers.
  Without it, the project will compile but crash on boot when allocating
  `lv_draw_buf1`.
- `ChipVariant=prev3` — for all currently shipping ESP32-P4 units (rev v3.0
  and earlier). If Espressif releases a `postv3` variant, change this and
  re-test.
- `FlashSize=16M` — module is 16 MB. Mismatching this corrupts the partition
  layout.
- `FlashMode=qio` — module supports QIO; using DIO underutilizes flash bandwidth.

## Partition scheme rationale

Default: **`app3M_fat9M_16MB`** (3 MB APP / 9 MB FATFS / ~3 MB unallocated).

- 3 MB APP: enough for a typical LVGL UI with several screens, network stack,
  and a few sensors. The reference 0704 firmware uses ~2 MB of this.
- 9 MB FATFS: room for assets, logs, OTA-staged files, captured data.
- Unused: leaves headroom for an OTA setup if you migrate later.

**When to switch to a custom `partitions.csv`:**
- You need true OTA (two APP slots): scheme `min_spiffs` or write your own
  with `app0` + `app1` slots.
- You need >9 MB of FAT storage: write your own with the surplus.
- You ship without filesystem at all and want maximum APP size: `huge_app`
  (3 MB APP, no FS).

## USB ports — don't mix them up

The board has **two USB-C connectors** on the left edge:

| Connector | Label | Purpose |
|---|---|---|
| Left (H1) | **USB to UART** | Serial debug + flashing via CH343P UART chip. Use this for `arduino-cli upload` and Serial monitor. |
| Right (H2) | **USB OTG** | High-speed USB native peripheral. Used for USB-host applications (mass storage, HID, etc.). NOT for flashing. |

`upload.port=auto` in `project.json` will detect the left port automatically
when the board is plugged in.

## Boot mode (download mode)

To enter download mode (rarely needed — `arduino-cli upload` triggers it
automatically via the CH343P DTR/RTS lines):

1. Hold **BOOT** button (Key2)
2. Press **RESET** button (Key1)
3. Release **BOOT**

## Common gotchas

| Symptom | Cause | Fix |
|---|---|---|
| `Invalid FQBN: invalid option 'CPUFreq'` | ESP32-P4 board doesn't expose CPUFreq | Remove `cpu_freq_mhz` from `project.json` (already excluded by `board-profile.md`) |
| `undefined reference to esp_smartconfig_*` at link time | core 3.3.8 has a bug where SmartConfig is referenced unconditionally even though P4 has no native WiFi | Guard SmartConfig calls with `#if !CONFIG_ESP_WIFI_REMOTE_ENABLED` (see AsyncIoTManager fix in 0704 project) |
| Display init looks fine but touch reads garbage | landscape orientation set but touch axes not swapped | Call `esp_lcd_touch_set_swap_xy(handle, true)` after `touch_gt911_init()` |
| LVGL draw buffer allocation fails | PSRAM not enabled | Verify `PSRAM=enabled` in FQBN options |
| Boot loops with `assert failed: ... cache_hal.c` | external memory encryption + DMA2D mis-aligned | Make sure draw buffers are 16-byte aligned (`heap_caps_aligned_alloc(16, ...)`). Our `Display.cpp` template handles this. |
| WiFi never connects | C6 companion firmware not loaded | Out of scope for this skill — see `esp_hosted` setup. The current display-only template doesn't include WiFi. |

## Recommended dev loop

1. **Generate a project** with this skill (creates `.ino`, `Display.h/cpp`, `lv_conf.h`)
2. **Generate `project.json`** with `esp32-arduino-development` (reads `board-profile.md`)
3. **Compile** with `esp32-arduino-development` (`arduino-cli compile` driven by the skill)
4. **Iterate on UI** — only the `.ino` and `src/Display/` change between builds; libraries stay stable
5. **Flash** when ready (`esp32-arduino-development` triggers `arduino-cli upload`)

## When to update libraries

Watch for new releases on the Waveshare wiki Resources section. When a new
demo bundle drops:

1. Download and extract the `Arduino/libraries/` folder
2. Update this skill's `libraries/` directory
3. Bump versions and dates in `libraries/MANIFEST.md`
4. Bump skill `version` in `SKILL.md` frontmatter
5. Add `CHANGELOG.md` entry
6. Next time the skill creates a project, the user's `../libraries/` will be
   flagged as out-of-date

Do **not** auto-update from the Arduino registry — the `displays` library
isn't there at all, and Waveshare's customized `lv_conf.h` and `displays`
configs would be lost.
