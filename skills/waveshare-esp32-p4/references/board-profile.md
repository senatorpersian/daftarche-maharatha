# Arduino Board Profile — Waveshare ESP32-P4 Module DEV KIT B

> **Consumed by `esp32-arduino-development`** when generating `project.json` for
> a project on this board. All values below are literal — copy them verbatim
> into the corresponding `project.json` fields.

## Board identity

- **SKU**: 30843
- **Product**: ESP32-P4 Module DEV KIT B
- **Bundled display**: 7-DSI-TOUCH-A (7", 720×1280, GT9271 capacitive touch)
- **MCU**: ESP32-P4NRW32 (16 MB flash + 32 MB stacked PSRAM, octal mode)
- **WiFi/BT**: ESP32-C6 companion via SDIO (`esp_wifi_remote` + `esp_hosted`)

## project.json values

| Field | Value | Notes |
|---|---|---|
| `framework.core` | `esp32:esp32` | |
| `framework.core_version` | **≥ 3.2.0** | Older versions lack ESP32-P4 support. Pin to the latest stable that has been tested with this board (currently 3.3.8). |
| `board.fqbn` | `esp32:esp32:esp32p4` | "ESP32P4 Dev Module" in Arduino IDE Board menu. |
| `board.flash_size` | `16M` | Literal `16M`, not `16MB`. |
| `board.flash_mode` | `qio` | Octal flash on this module. |
| `board.flash_freq` | `80` | MHz — supported safely. |
| `board.partition_scheme` | `app3M_fat9M_16MB` | Recommended: 3 MB APP + 9 MB FATFS. Leaves room for OTA-less applications with FATFS storage. Use a custom `partitions.csv` if you need OTA slots. |
| `board.fqbn_extra_options` | `USBMode=default,CDCOnBoot=default,MSCOnBoot=default,DFUOnBoot=default,UploadMode=default,PSRAM=enabled,EraseFlash=none,JTAGAdapter=default,ChipVariant=prev3` | `PSRAM=enabled` is mandatory — the Display layer requires PSRAM for draw buffers. `ChipVariant=prev3` matches all currently shipping units (rev v3.0+). Note: ESP32-P4 board does **not** expose `CPUFreq` as an FQBN option. |
| `upload.upload_speed` | `921600` | Lower to `115200` if uploads fail. |
| `upload.port` | `auto` | The DEV-KIT exposes USB-CDC via the CH343P UART chip on the **left-most** Type-C port (labeled `USB to UART`). |
| `monitor.baudrate` | `115200` | Standard. |
| `build.libraries_path` | `../libraries` | Standard ErabliTEK shared-libs convention. |
| `build.output_dir` | `build` | Keeps the project root clean. |
| `build.bin_name` | `<project_name>.ino.esp32.bin` | Optional — only set if you have OTA scripts pointing to a fixed name. |

## Required libraries

The `waveshare-esp32-p4-devkit-b` skill maintains and syncs these into
`../libraries/`. Versions in `libraries/MANIFEST.md` are authoritative — do NOT
install from the public Arduino registry as Waveshare ships customized versions.

| Library | Source | Notes |
|---|---|---|
| `displays` | Waveshare demo bundle | Custom DSI/touch init for the 7/8/10.1 inch panels. No public Arduino registry equivalent. |
| `GFX_Library_for_Arduino` | 1.6.0 (Waveshare-bundled) | Provides `Arduino_DSI_Display`. |
| `lvgl` | 9.3.0 | Standard upstream. The `lv_conf.h` is project-local (sits in the project root, not inside the lib). |

## Provisioning notes for esp32-arduino-development

When `esp32-arduino-development` generates `project.json` for a project created
by this skill:

1. Skip its interactive board questions — read the values above instead.
2. Still ask the user to confirm `framework.core_version` (don't fabricate;
   query `arduino-cli core search esp32` for the latest stable, propose it).
3. Do NOT install the libraries listed under "Required libraries" — the
   Waveshare skill handles that.
4. Suggest the user create `partitions.csv` only if they explicitly need an
   OTA setup; the default `app3M_fat9M_16MB` covers single-firmware deployments.

## What this profile does NOT cover

- Custom partition schemes (e.g. dual-OTA + FATFS) — user must provide their
  own `partitions.csv` and set `partition_scheme=custom` in `project.json`.
- WiFi/BT via the C6 companion — this requires `esp_hosted` + `esp_wifi_remote`
  components which are not in scope of this skill.
- Camera (CSI), Ethernet (RMII), audio codec, SD card — these peripherals are
  on the board and pinned out (see `pinout.md`), but no init layer is provided.
