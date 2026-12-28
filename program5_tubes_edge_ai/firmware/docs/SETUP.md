# Setup, Build, and Upload

## PlatformIO on Windows

Prerequisites: Python 3.12, Git, PlatformIO CLI, and internet access to download dependencies. Run these commands from `program5_tubes_edge_ai/firmware/` (the directory containing `platformio.ini`) in PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install platformio
Copy-Item firmware\dryguard\src\Secrets.example.h firmware\dryguard\src\Secrets.h
```

Fill in `firmware\dryguard\src\Secrets.h` before building firmware for the device:

```cpp
#define BLYNK_TEMPLATE_ID "TMPL662RYRQiX"
#define BLYNK_TEMPLATE_NAME "DryGuard Edge AI"
#define BLYNK_AUTH_TOKEN "YOUR_DEVICE_TOKEN"
#define WIFI_SSID "YOUR_PRIMARY_2G4_WIFI"
#define WIFI_PASSWORD "YOUR_WIFI_PASSWORD"
// Optional secondary 2.4 GHz Wi-Fi / hotspot (auto failover if primary drops)
#define WIFI_FALLBACK_SSID ""
#define WIFI_FALLBACK_PASSWORD ""
```

Keep `Secrets.h` local — never commit it. Run `git check-ignore firmware\dryguard\src\Secrets.h` to confirm the `**/Secrets.h` ignore rule is active. Wi-Fi and Blynk lifecycles are decoupled:

- If `WIFI_SSID` is empty, the firmware compiles and runs in **offline Local-Only Edge AI** mode.
- If `WIFI_SSID` is set and `BLYNK_AUTH_TOKEN` is empty, Wi-Fi connects for the **3 Weather APIs** (Hybrid Edge AI) without Blynk Cloud.

Build first:

```powershell
.\.venv\Scripts\python.exe -m platformio run -e esp32dev
```

`platformio.ini` pins `espressif32 @ 7.1.3` (Arduino ESP32 core 2.0.17), `min_spiffs.csv` partitions, **`flash_mode = dout` at `40 MHz` (`board_build.f_flash = 40000000L`)** for ESP32-D0WD-V3 clone compatibility, `blynkkk/Blynk @ 1.3.2`, and `waspinator/AccelStepper @ 1.64.0`.

The expected result is `SUCCESS`, with firmware in `.pio/build/esp32dev/`. Upload only after checking the board, wiring, and initial rack position. Replace `COM3` with the port reported by `device list`:

```powershell
.\.venv\Scripts\python.exe -m platformio device list
.\.venv\Scripts\python.exe -m platformio run -e esp32dev -t upload --upload-port COM3
.\.venv\Scripts\python.exe -m platformio device monitor --port COM3 --baud 115200
```

## Arduino IDE

1. Install **esp32 by Espressif Systems** version **2.0.17** (matching PlatformIO `espressif32 @ 7.1.3`).
2. Install libraries **Blynk 1.3.2** and **AccelStepper 1.64.0**.
3. Open `firmware/dryguard/dryguard.ino` (Arduino compiles `.cpp` files in `src/` recursively; `setup()` and `loop()` live in `firmware/dryguard/src/main.cpp`).
4. Prepare `firmware/dryguard/src/Secrets.h`, select **ESP32 Dev Module**, **Partition Scheme: Minimal SPIFFS**, **Flash Mode: DOUT**, **Flash Frequency: 40MHz**, and the active COM port, then Verify and Upload.

## Hardware Pinout and Calibration

All pins, calibration constants, and RTOS intervals are defined in `firmware/dryguard/src/config/HardwareConfig.h`:

| Peripheral | Interface / Polarity | ESP32 GPIO | Live Calibrated Settings |
|---|---|---|---|
| **AHT25** (Temp & RH) | I2C (`0x38`, 100 kHz, 3.3 V, CRC-8) | `SDA=22`, `SCL=23` | `kAhtTempOffsetC = -2.1f`, `kAhtRhOffsetPct = -10.0f` |
| **Rain Sensor** (MH-RD) | ADC1 12-bit (`ADC_11db`, inverted) | `GPIO 34` | `Dry = 4095`, `Wet = 1909`, deadband `0.05`, override `>= 0.35` |
| **LDR Sensor** | ADC1 12-bit (`ADC_11db`, inverted) | `GPIO 35` | `Dark = 3766`, `Bright = 2154` |
| **28BYJ-48 + ULN2003** | `HALF4WIRE` (`IN1, IN3, IN2, IN4`) | `13, 12, 14, 27` | Travel `0..4000` steps, `1000` steps/s max, `1000` steps/s² accel |

Power the ULN2003/28BYJ-48 from a regulated **5 V** supply with a common ground to the ESP32. Power the AHT25 and analog dividers from **3.3 V** so ADC inputs stay within ESP32 limits.

Use the built-in Serial CLI (`115200 baud`) to inspect sensors, verify Edge AI parity, or re-calibrate:

```text
help
status
diag i2c
parity
weather
cal rain_dry | cal rain_wet | cal ldr_dark | cal ldr_bright | cal aht
mode auto | mode extend | mode retract | mode off
```

## 3-API Weather Consensus

When Wi-Fi is connected, `WeatherService` polls three public HTTPS weather APIs sequentially every **15 minutes** (configured for Dayeuhkolot / Telkom University, Kab. Bandung: `-6.9733, 107.6303`, `adm4 = 32.04.12.2002`):

1. **BMKG Publik** (`www.bmkg.go.id/publik/cuaca/32.04.12.2002`) — official Indonesian forecast (`Sumber: BMKG`).
2. **Open-Meteo** (`api.open-meteo.com/v1/forecast`, 3-hour window).
3. **MET Norway / Yr.no** (`api.met.no/weatherapi/locationforecast/2.0/compact`, `If-Modified-Since` caching).

If all three fail or cached weather becomes older than **45 minutes**, the Edge AI engine automatically falls back from the 10-feature Hybrid Decision Tree to the 8-feature Local-Only Decision Tree.

## First Boot and Firmware Upgrades

The system starts **OFF** (`V9=3`, `V8="SYSTEM OFF"`) on every boot. Checkpoints are stored only in NVS `dryguard_v3/state`; older namespaces are ignored and left untouched. If no valid checkpoint exists, the position estimate starts at `0` (retracted). Align the rack with the retracted position before enabling `mode auto` or setting Blynk `V9=0` (`AUTO`), because the mechanism has no limit switch or encoder.

With a valid checkpoint, saved position, target, and mode are restored while power still starts OFF. Compare the reported `[STATE]` estimate with the physical position before enabling motion.

## Blynk Dashboard (`TMPL662RYRQiX`, `V1..V10`)

Create the following **10 Free-Tier datastreams** (`V1..V10`) in Blynk template **`TMPL662RYRQiX`** (`DryGuard Edge AI`):

| Virtual Pin | Name | Type / Range | Function |
|---|---|---|---|
| `V1` | `temp_c` | Double (`°C`) | AHT25 temperature (falls back to 3-API consensus if AHT25 unavailable) |
| `V2` | `rh_pct` | Double (`%`) | AHT25 relative humidity (falls back to 3-API consensus if AHT25 unavailable) |
| `V3` | `ldr_norm` | Double (`0..1`) | Normalized ambient light (`0` = dark, `1` = bright) |
| `V4` | `rain_norm` | Double (`0..1`) | Normalized rain intensity (`0` = dry, `1` = heavy rain) |
| `V5` | `drying_index` | Double (`0..100`) | Computed drying suitability index (`%`) |
| `V6` | `ai_class` | Integer (`0..3`) | Edge AI class (`0=JEMUR_OPTIMAL`, `1=WASPADA_PROAKTIF`, `2=HUJAN_DARURAT`, `3=MALAM_LEMBAB`) |
| `V7` | `ai_confidence` | Double (`0..100`) | Edge AI prediction confidence (`%`) |
| `V8` | `position_text` | String | `SYSTEM OFF`, `RETRACTED`, `EXTENDED`, `PARTIAL`, `EXTENDING >>`, `<< RETRACTING` |
| `V9` | `override_mode` | Integer (`0..3`) | Control override: `0=AUTO`, `1=EXTEND`, `2=RETRACT`, `3=OFF` |
| `V10` | `weather_consensus` | String | Consensus summary (e.g. `3/3 API R:12% C:40% Sumber:BMKG` or `OFFLINE (LOCAL AI)`) |

Device state is authoritative after reconnect: on boot/restart, `V9` is published as `3` (`OFF`) and `V8` as `SYSTEM OFF` until the user selects `V9=0` (`AUTO`), `V9=1` (`EXTEND`), or `V9=2` (`RETRACT`). A companion custom mobile dashboard HTML widget is available at `program5_tubes_edge_ai/blynk/dryguard-mobile.html`.

## References

- [PlatformIO — ESP32 Dev Module](https://docs.platformio.org/en/latest/boards/espressif32/esp32dev.html)
- [Arduino — Sketch Specification](https://docs.arduino.cc/arduino-cli/sketch-specification/)
- [Espressif — Preferences (NVS)](https://docs.espressif.com/projects/arduino-esp32/en/latest/api/preferences.html)
- [AccelStepper — Class Reference](https://www.airspayce.com/mikem/arduino/AccelStepper/classAccelStepper.html)
- [Blynk — Data Transmission Limits](https://docs.blynk.io/en/blynk-library-firmware-api/limitations-and-recommendations)
