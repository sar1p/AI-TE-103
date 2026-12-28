# Troubleshooting Resets, I2C, and Movement Issues

## Collect Evidence from the Serial Monitor

Open the Serial Monitor at **115200 baud** before reproducing an issue. Boot and status logs follow this format:

```text
[BOOT] DryGuard firmware | reset=<REASON> (<CODE>) | SDK=<VERSION>
[DIAG] heap_free=<BYTES> bytes | heap_min=<BYTES> bytes
[STATE] estimate=<STEPS> target=<STEPS> power=<0/1> mode=<MODE>
[S_INIT] aht_ready=1
```

Type `status` at any time to inspect `[STATUS]`, `[SENSOR]`, `[WEATHER]`, `[AI]`, and heap diagnostics. Reset reasons come from `esp_reset_reason()` ([Espressif docs](https://docs.espressif.com/projects/esp-idf/en/stable/esp32/api-reference/system/misc_system_api.html#reset-reason)):

| Reason | Meaning and Next Checks |
|---|---|
| `BROWNOUT` | Low supply voltage under Wi-Fi TX or motor load; use a dedicated 5 V supply for ULN2003/motor with common GND and thick USB power cable |
| `TASK_WATCHDOG` / `INTERRUPT_WATCHDOG` | A task blocked the scheduler; capture the full serial backtrace |
| `PANIC` | Capture the error message and backtrace; decode against `.pio/build/esp32dev/firmware.elf` |
| `POWER_ON` / `EXTERNAL_RESET` | Check USB cable, power supply, and `EN` pin wiring |
| `SOFTWARE_RESET` / `UNKNOWN` | Inspect log lines immediately before reboot; Wi-Fi reconnect does not trigger a software reboot |

## Boot Loop / `invalid header` After Flashing

Some ESP32-D0WD-V3 clone boards fail to boot with default `dio` / `80 MHz` flash settings. Confirm `platformio.ini` uses:

```ini
board_build.flash_mode = dout
board_build.f_flash = 40000000L
```

(In Arduino IDE, select **Flash Mode: DOUT** and **Flash Frequency: 40MHz**.)

## AHT25 Not Detected (`ahtOk=0` or `I2C line stuck LOW`)

- Verify wiring matches `HardwareConfig.h`: **`SDA = GPIO 22`**, **`SCL = GPIO 23`**, **`VCC = 3.3 V`**, **`GND = GND`** (address `0x38`). Do not wire to legacy `GPIO 21` or `5 V`.
- Run `diag i2c` in the Serial Monitor. The firmware checks idle-HIGH levels on candidate pins before initializing `Wire` (skipping `Wire.begin()` if a line is shorted LOW) and probes alternate pin pairs if `0x38` is not found on `22/23`.
- If AHT25 reads slightly warm or humid due to PCB proximity, adjust `kAhtTempOffsetC` (default `-2.1f`) and `kAhtRhOffsetPct` (default `-10.0f`) in `HardwareConfig.h`.

## 5 V Stepper Motor (28BYJ-48) and ULN2003

- Confirm ULN2003 inputs match `IN1=13, IN2=12, IN3=14, IN4=27` (initialized in `MotorService` as `HALF4WIRE` with `IN1, IN3, IN2, IN4`).
- Power the ULN2003 from a **5 V** source with a common ground to the ESP32 — never power the motor from an ESP32 GPIO or 3.3 V rail.
- If the motor vibrates without rotating, verify the `IN1..IN4` order and ensure `5 V` does not sag under load. If it misses steps under clothesline load, lower `kMotorMaxSpeed` and `kMotorAcceleration` in `HardwareConfig.h`.

## Wi-Fi, 3 Weather APIs, or Blynk (`V1..V10`) Not Updating

- Confirm `firmware/dryguard/src/Secrets.h` exists and has non-empty 2.4 GHz `WIFI_SSID`/`WIFI_PASSWORD` and `BLYNK_AUTH_TOKEN` for template `TMPL662RYRQiX`. Blank credentials intentionally disable networking.
- Wi-Fi automatically retries every `10 s` and alternates between `WIFI_SSID` (PRIMARY) and `WIFI_FALLBACK_SSID` (FALLBACK) if configured.
- Run `weather` in Serial Monitor to force an immediate 3-API fetch (BMKG, Open-Meteo, MET Norway). If all 3 APIs are unreachable, `V10` shows `OFFLINE (LOCAL AI)` and the firmware continues operating autonomously with the 8-feature Local Edge AI tree.
- Confirm all 10 datastreams (`V1..V10`) exist in Blynk template `TMPL662RYRQiX`, especially `V9` (`override_mode`, Integer `0..3`) for control. On reconnect, device state (`V9=3` OFF on boot) is authoritative and overwrites stale cloud UI values.

## Position or Resume Does Not Match

Because this open-loop stepper design has no limit switch or encoder, sudden power loss or missed steps can cause a mismatch between the saved NVS step estimate (`dryguard_v3/state`) and the physical rack position. Every boot starts **OFF** (`V9=3`) so you can verify or manually align the rack before enabling `V9=0` (`AUTO`) or `mode auto`.
