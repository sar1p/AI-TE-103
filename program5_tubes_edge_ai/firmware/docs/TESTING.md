# Testing

## Automated Native C++ Unit Tests (46/46)

Run from `program5_tubes_edge_ai/firmware/`:

```powershell
python tools/run_tests.py
```

The runner requires GCC (`g++`) or Clang (`clang++`) on `PATH` (or set `CXX` to the compiler executable path). It compiles the **exact same C++11 firmware sources** with `-std=c++11 -Wall -Wextra -Werror -pedantic -O2` and executes **5 suites (46 tests total)**:

| Suite | File | Tests | Coverage |
|---|---|---|---|
| **Core Controller** | `tests/test_controller.cpp` | **20** | Startup OFF, weather response, hysteresis & invalid-ADC recovery, mode transitions, manual override, pause/resume, `0..4000` travel bounds, hold checkpoints, corrupt record rejection, debounce across `millis()` wrap |
| **Blynk Gateway** | `tests/test_blynk_gateway.cpp` | **6** | Initial `V1..V10` publish, `V9` override (`0=AUTO`, `1=EXTEND`, `2=RETRACT`, `3=OFF`), invalid `V9` ignored, offline `OFFLINE (LOCAL AI)` label on `V10`, reconnect full 10-pin refresh, priority PRIMARY <-> FALLBACK Wi-Fi failover |
| **State Store (NVS)** | `tests/test_state_store.cpp` | **8** | `dryguard_v3/state` load with startup OFF, unrelated namespace isolation, corrupt checksum / wrong length/type rejection, save/load round-trip, invalid state rejection, init failure, short-write retry & deduplication |
| **Weather Parsers** | `tests/test_weather_parsers.cpp` | **4** | BMKG live fixture (`code 61 = Hujan Ringan`), Open-Meteo live fixture, MET Norway live fixture + 1300 B early-truncation parsing, 3-API consensus (`3/3`, `2/3`, `0/3` offline) |
| **Edge AI & AHT25** | `tests/test_edge_ai.cpp` | **8** | 8/8 Python-vs-C++ parity vectors (`V0..V3` Local 8-feat + `H0..H3` Hybrid 10-feat), inverted ADC normalization & `0.05` rain deadband, `N=3` hysteresis & `>= 0.35` immediate safety override, stale weather fallback to Local AI, 10-min trend ring buffer, AHT25 CRC-8 valid/corrupt/busy/init handling |

The gateway suite copies headers into untracked `build/native/gateway/src/` with dummy credentials; it never reads or overwrites your private `firmware/dryguard/src/Secrets.h`.

## Configured ESP32 Firmware Build Check

After setting up PlatformIO, verify both offline and network-enabled firmware compilation:

```powershell
.\.venv\Scripts\python.exe -m platformio run -e esp32dev
.\.venv\Scripts\python.exe tools/check_configured_build.py
```

`check_configured_build.py` refuses to overwrite an existing `Secrets.h` and removes the temporary dummy header after building. Rebuild with your real local `Secrets.h` before uploading to hardware.

## On-Device Verification & Serial CLI Matrix

Host stubs verify firmware logic, parsers, and model parity, while physical behavior (I2C wiring, 5 V stepper load, Wi-Fi/TLS stability, Blynk cloud latency) is verified on the ESP32 over Serial (`115200 baud`):

| Check / Scenario | Command / Action | Expected Result |
|---|---|---|
| AHT25 I2C health | `diag i2c` | Detects `0x38 (AHT25)` on `SDA=GPIO22`, `SCL=GPIO23`; CRC-8 `readOk=1` with realistic calibrated `T` and `RH` |
| Edge AI parity & speed | `parity` | `[PARITY_SUMMARY] 8/8 vectors PASS`, sub-microsecond inference (`~0.025–0.030 us/call`) |
| 20× sensor calibration | `cal rain_dry`, `cal rain_wet`, `cal ldr_dark`, `cal ldr_bright`, `cal aht` | Stable 20-sample mean/std matching `HardwareConfig.h` (`4095/1909`, `3766/2154`) |
| 3-API weather consensus | `weather` then `status` | `ok=3/3`, `Sumber:BMKG`, valid `risk` and `cloud` values, `hybrid=1` |
| First boot safety | Power cycle / reset | Boots OFF (`power=0`, `V9=3`, `V8="SYSTEM OFF"`); align rack before `mode auto` or `V9=0` |
| Rain safety override | Wet rain plate (`rainNorm >= 0.35`) in `AUTO` | Immediate `HUJAN_DARURAT` (`class=2`, `override=1`) and retract to `0` |
| Manual override (`V9`) | Set `V9=1` (`EXTEND`), `V9=2` (`RETRACT`), `V9=3` (`OFF`), `V9=0` (`AUTO`) | Stepper moves smoothly (`0..4000`), `V8` updates live, `V9=3` holds position and saves NVS checkpoint |
| Wi-Fi / Blynk reconnect | Toggle hotspot or router | Local Edge AI continues controlling motor; dashboard `V1..V10` refreshes cleanly on reconnect |
