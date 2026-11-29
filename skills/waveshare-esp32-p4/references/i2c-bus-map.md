# I2C Bus Map — ESP32-P4 Module DEV KIT B

The board has **one shared I2C bus** on `SDA=GPIO7`, `SCL=GPIO8`. Multiple
peripherals sit on this bus. Pull-up resistors are already populated on the
board — **do not enable internal pull-ups** in code (`pinMode(7, INPUT_PULLUP)`
would parallel them and is unnecessary).

## Devices on the bus

| Address | Device | Component | Notes |
|---|---|---|---|
| `0x18` | **ES8311 audio codec** | U8 | Mono codec for the speaker (NS4150B PA on output) and onboard MEMS mic. |
| `0x5D` (primary) or `0x14` (alt) | **GT9271 capacitive touch** | on the 7-DSI-TOUCH-A panel | Up to 10 simultaneous touch points. The Waveshare `displays` library probes both addresses on init. |
| varies | **Display PMIC / bridge** | inside the 7-DSI-TOUCH-A FFC connector | Used to control panel power rails, backlight PWM, and reset sequencing. The `displays` library handles this opaquely; user code does **not** address it directly. |

## Connectors that expose the same bus externally

- **J10** (I2C, 4-pin SH1.0): GND, 3.3V, SDA, SCL — same bus, same pull-ups. Use for external sensors.
- **P6 header pins 3 (SDA) and 5 (SCL)** — same bus, same pull-ups.

If you add an external device to J10 or P6, **make sure its address doesn't
collide with the onboard devices above** (0x18, 0x5D, 0x14).

## Initialization sequence (handled by the `displays` library)

1. Configure GPIO7/8 as I2C0 SDA/SCL via `Wire.begin(SDA, SCL)` or the
   library's own `DEV_I2C_Init()` call (returns a `DEV_I2C_Port` handle).
2. `display_init(port)` configures the panel PMIC / bridge.
3. `touch_gt911_init(port)` initializes GT9271 touch and returns
   `esp_lcd_touch_handle_t`.
4. The user (or the `Display.cpp` template) then proceeds with `gfx->begin()`
   and LVGL setup.

## Address discovery (debugging)

If you suspect an I2C issue, scan the bus from a sketch:

```cpp
Wire.begin(7, 8);
for (uint8_t addr = 1; addr < 127; addr++) {
  Wire.beginTransmission(addr);
  if (Wire.endTransmission() == 0) Serial.printf("Found 0x%02X\n", addr);
}
```

Expected hits on a healthy DEV-KIT-B (with display attached): **0x18** (codec)
and **0x5D** (or 0x14, touch).

## I3C bus

The board also exposes a separate **I3C** bus on connector **J9**. I3C is
electrically compatible with I2C in legacy mode but uses different ESP32-P4
peripheral pins (not GPIO7/8). The Waveshare libraries do not currently use
I3C. Treat J9 as a side connector for advanced sensors that need I3C.
