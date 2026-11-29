# GPIO Pinout — ESP32-P4 Module DEV KIT B (SKU 30843)

> Source: official Waveshare schematic (`schematics/ESP32-P4-Module-DEV-KIT-schematic.pdf`),
> verified against the wiki pinout section. GPIO numbers below are the
> Arduino-usable numbers (`pinMode(N, ...)`, `digitalWrite(N, ...)`).

## Reserved by board peripherals — do NOT reuse

| Function | Pin(s) | Notes |
|---|---|---|
| **MIPI-DSI** (display) | dedicated | Not exposed as GPIOs. Lane bit rate up to 1.5 Gbps × 2 lanes. |
| **MIPI-CSI** (camera) | dedicated | Same — dedicated peripheral pins, not muxable. |
| **I2C0 bus** (shared) | SDA=`GPIO7`, SCL=`GPIO8` | See `i2c-bus-map.md`. **Do not use these for GPIO.** |
| **I2S audio** | MCLK=`GPIO13`, SCLK=`GPIO12`, ASDOUT=`GPIO11`, LRCK=`GPIO10`, DSDIN=`GPIO9` | Connected to ES8311 codec (U8) and NS4150B PA (U9). |
| **PA enable** | `GPIO53` | Active high → enables NS4150B speaker amp. Keep low if speaker unused (saves power). |
| **Ethernet RMII** | TXD0=`GPIO34`, TXD1=`GPIO35`, TX_EN=`GPIO49`, RXD0=`GPIO29`, RXD1=`GPIO30`, CRS_DV=`GPIO28`, REF_CLK=`GPIO50`, MDC=`GPIO31`, MDIO=`GPIO52`, PHY_RESET=`GPIO51` | IP101GRI PHY, 100 Mbit. PoE header at H4. |
| **MicroSD (SDIO)** | CLK=`GPIO43`, CMD=`GPIO44`, D0=`GPIO39`, D1=`GPIO40`, D2=`GPIO41`, D3=`GPIO42` | Internal pull-ups required (board has them). |
| **USB OTG (HS)** | dedicated USB1P1 pins | Type-A receptacle at H2 (jumper-switchable host/device via H3 SEL pin). |
| **USB CDC debug** | dedicated USBD pins | Routed through CH343P UART chip (U1) to the left Type-C port labeled `USB to UART`. |
| **C6 UART debug** (P2 connector) | RXD=ESP32-P4 pin 5 (`C6_U0RXD`), TXD=ESP32-P4 pin 4 (`C6_U0TXD`) | These signals talk to the C6 companion chip, not exposed as Arduino GPIOs. |
| **BOOT button** (Key2) | `GPIO35`-routed (also Ethernet TXD1 — board reuse) | Hold while pressing RST to enter download mode. |
| **RESET button** (Key1) | `CHIP_PU` | Hardware reset, no GPIO. |
| **LED indicator** (D2) | `GPIO45` (via Q1 P-channel MOSFET) | Power/activity LED. Active LOW (Q1 is P-MOSFET → GPIO low = LED on). |

## Available for user GPIO — exposed on the 40-pin Pi-compatible header (P6)

The header lists the pin number → GPIO mapping. P6 mirrors the Raspberry Pi
2×20 pinout for compatibility, but the GPIO numbers are P4-native (not Pi BCM
numbers). Pins below come from the silkscreen labels on the board top side.

| P6 pin | Signal | Type | Notes |
|---|---|---|---|
| 1 | 3.3V | power | ESP_3V3 rail |
| 2 | 5V | power | VCC_5V |
| 3 | GPIO7 | I2C SDA | Shared bus — pull-ups already on board |
| 4 | 5V | power | |
| 5 | GPIO8 | I2C SCL | Shared bus — pull-ups already on board |
| 6 | GND | ground | |
| 7 | GPIO22 | GPIO | |
| 8 | GPIO23 | GPIO | UART possible |
| 9 | GND | ground | |
| 10 | GPIO20 | GPIO | UART possible |
| 11 | GPIO21 | GPIO | |
| 12 | GPIO6 | GPIO | |
| 13 | GPIO5 | GPIO | |
| 14 | GND | ground | |
| 15 | GPIO4 | GPIO | |
| 16 | GPIO3 | GPIO | |
| 17 | 3.3V | power | |
| 18 | GPIO2 | GPIO | |
| 19 | GPIO1 | GPIO | SPI MOSI candidate |
| 20 | GND | ground | |
| 21 | GPIO36 | GPIO | |
| 22 | GPIO0 | GPIO | **Strapping pin — keep high during boot** |
| 23 | GPIO32 | GPIO | |
| 24 | GPIO33 | GPIO | |
| 25 | GND | ground | |
| 26 | GPIO48 | GPIO | |
| 27 | GPIO53 | GPIO | **Also drives speaker PA enable** — drive low if you use this pin as input or speaker is unintended |
| 28 | GPIO47 | GPIO | |
| 29 | GPIO46 | GPIO | |
| 30 | GND | ground | |
| 31 | GPIO45 | GPIO | **Also drives onboard indicator LED** — toggling this changes LED state |
| 32 | GPIO27 | GPIO | |
| 33 | GPIO54 | GPIO | |
| 34 | GND | ground | |
| 35 | GPIO37 | GPIO | |
| 36 | GPIO26 | GPIO | |
| 37 | GPIO38 | GPIO | |
| 38 | GPIO25 | GPIO | (was GPIO_DM in some refs — verify against schematic) |
| 39 | GND | ground | |
| 40 | GPIO24 | GPIO | (was GPIO_DP in some refs — verify against schematic) |

## Other connectors

- **J9** — I3C 4-pin SH1.0 connector (GND, GPIO3, SDA-I3C, SCL-I3C). I3C peripheral, distinct from the I2C bus on GPIO7/8.
- **J10** — I2C 4-pin SH1.0 connector (GND, 3.3V, SDA, SCL). Same I2C bus as GPIO7/8 (parallel exposure).
- **J3 / J4** — DSI / CSI ribbon connectors (display + camera). FFC compatible.
- **J6** — RTC battery 2-pin GH1.25 connector. ESP_VBAT rail.
- **H1** — USB-C left (USB to UART, debug)
- **H2** — USB-C right (USB OTG host/device, jumper H3 selects mode)
- **H4** — PoE header
- **H5** — Boot/Reset header (5V OUT + GND)
- **H6** — RTC battery alternate header
- **P7 / P8** — Speaker terminals (PA_OUTL+ / PA_OUTL-)
- **MIC1** — onboard MEMS microphone, connected to ES8311 codec
- **D2** — onboard indicator LED (driven by GPIO45 through Q1)

## Strapping pins — handle with care

ESP32-P4 strapping pins must be at the right level at boot:

| Pin | At boot | Function |
|---|---|---|
| `GPIO0` | high (default — pull-up on board) | Boot mode (low = download mode) |
| `GPIO1`, `GPIO2`, `GPIO3` | board defaults — see datasheet pp. 24-27 | Reserved for ROM bootloader configuration |

If you wire external loads to these pins, ensure they don't pull a strapping
pin to the wrong level during reset. The schematic shows the board-level pulls
already in place; respect them.

## Cross-reference: ESP32-P4 chip pin → silkscreen GPIO

The chip has 88 physical pins, but the silkscreen on the board uses the
Espressif logical GPIO numbers (which match what Arduino expects). When in
doubt, the **silkscreen number on the board** is what you use in code.
