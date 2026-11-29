# Display Subsystem Spec — 7-DSI-TOUCH-A on DEV KIT B

## Panel

- **Resolution**: **720 × 1280** (portrait native)
- **Diagonal**: 7"
- **Type**: IPS, optical-bonded, 450 cd/m² brightness
- **Color depth**: RGB565 (16 bpp) used by Arduino driver. Panel supports up to RGB888.
- **Touch**: GT9271 capacitive, 10-point multi-touch, I2C interface
- **Backlight**: PWM-controllable via the bridge IC on the FFC connector,
  managed through the `displays` library (`set_display_backlight(port, value)`
  where value is 0-255).

## MIPI-DSI link

From `displays_config.h` (Waveshare-bundled), profile `SCREEN_7_DSI_TOUCH_A`:

| Parameter | Value |
|---|---|
| Data lanes | 2 |
| Lane bit rate | **1000 Mbps per lane** (1 Gbps × 2 = 2 Gbps total) |
| Pixel clock (`prefer_speed`) | **80 MHz** |
| HSPW (h-sync pulse width) | 50 |
| HBP (h-back porch) | 239 |
| HFP (h-front porch) | 33 |
| VSPW (v-sync pulse width) | 30 |
| VBP (v-back porch) | 20 |
| VFP (v-front porch) | 2 |
| Init commands | embedded in `vendor_specific_init_default[]` |

The ESP32-P4's DSI peripheral supports up to **1.5 Gbps per lane × 2 lanes**.
This panel uses 1.0 Gbps per lane, leaving headroom for 60 Hz refresh on
720×1280 with bandwidth margin per the Espressif IDF MIPI-DSI guide.

## Touch controller

- **Chip**: GT9271 (Goodix, GT911 family)
- **I2C address**: `0x5D` primary, falls back to `0x14` (the `displays`
  library probes both)
- **I2C bus**: shared with codec on `SDA=GPIO7`, `SCL=GPIO8`
- **Reset / Interrupt pins**: routed through the FFC connector and managed
  by the `displays` library — not exposed as GPIOs
- **Max simultaneous points**: 10 (driver returns up to 5 to LVGL by default
  in our `Display.cpp` template — bump `MAX_TOUCH_POINTS` if you need more)
- **Coordinate frame**: native panel orientation (portrait, 720 wide × 1280
  tall). When using landscape orientation in the project, call
  `esp_lcd_touch_set_swap_xy(handle, true)` after `touch_gt911_init()` to
  swap the touch axes to match the rotated panel.

## LVGL integration

The `Display.cpp` template uses **partial render mode** with two PSRAM
draw buffers. Each buffer is `width × DRAW_BUF_HEIGHT` 16-bit pixels
(default `DRAW_BUF_HEIGHT=50`):

```
buffer_size_bytes = 720 * 50 * 2 = 72000 bytes (≈70 KB) per buffer
total           = 2 buffers × 70 KB = 140 KB in PSRAM
```

You can lower `DRAW_BUF_HEIGHT` to 20 for memory-constrained projects (28 KB
× 2), or raise to 80 for slightly smoother repaints on full-screen widgets.
Don't go higher than ~120 — diminishing returns and risk of PSRAM contention
with WiFi (when added later via the C6 companion).

## DMA2D / PPA acceleration

The ESP32-P4 has hardware **PPA** (Pixel Processing Accelerator) and **2D-DMA**
modules for image rotation, scaling, and blending. These are **not** wired up
in the Arduino driver as of GFX_Library_for_Arduino 1.6.0 — Arduino LVGL
rendering is pure software. PPA support requires ESP-IDF + `esp_lvgl_adapter`,
which is beyond the scope of this skill.

If you need acceleration, the `references/datasheets/ESP32-P4_TRM.pdf`
chapter 37 documents the PPA register interface. But for typical HMI use
cases on this panel, software rendering is fast enough.

## Tearing

Without `esp_lvgl_adapter`'s tearing-avoid modes (which need IDF), tearing
is theoretically possible but rarely visible on this 60 Hz panel under
normal LVGL workloads. If you observe tearing on full-screen animations,
options are:

1. Use only `LV_DISPLAY_RENDER_MODE_PARTIAL` (already the default in our
   template) — partial updates rarely tear.
2. Reduce the LVGL refresh period (`LV_DEF_REFR_PERIOD` in `lv_conf.h`).
3. Migrate to ESP-IDF for full PPA + tear-avoid.

## Backlight ramp

The Waveshare starter and our `Display.cpp` template fade the backlight
0→255 over ~750 ms after `gfx->begin()` to hide the panel init flash.
Keep this even if it feels slow — going straight to 255 makes the boot
look glitchy as the LVGL widgets aren't ready yet.
