# Architecture and Data Flow

## Component Ownership and FreeRTOS Pinning

Wi-Fi, lwIP, and TLS system tasks run on **Core 0**, while application, motor, and weather tasks run on **Core 1** to prevent TLS/networking spikes from starving lwIP or jittering stepper pulses:

| Module | Responsibility | Runtime Owner |
|---|---|---|
| `app/Application` | Sensor orchestration, Edge AI evaluation, Serial CLI, checkpoints | `DryGuardApp` task, Core 1, prio 1 (`12288 B` stack) |
| `motor/MotorService` | `AccelStepper` (`HALF4WIRE`), travel limits (`0..4000`), snapshots | `DryGuardMotor` task, Core 1, prio 2 (`4096 B` stack) |
| `weather/WeatherService` | Sequential HTTPS polling of BMKG, Open-Meteo, MET Norway + NTP | `DryGuardWeather` task, Core 1, prio 1 (`14336 B` stack) |
| `weather/WeatherParsers` | Zero-heap chunk parsers and 3-API consensus combiner | `DryGuardWeather` / native tests |
| `ai/EdgeAiEngine` | 10-min trend ring buffer, Dual-Tree inference (`model_edge_ai.h`), hysteresis | `DryGuardApp` / native tests |
| `core/Controller` | Power, mode (`Automatic`, `Manual`, `Idle`), motion target, pause/resume | `DryGuardApp` / native tests |
| `core/SensorPolicy` | Legacy ADC bounds, validation, and hysteresis | `DryGuardApp` / native tests |
| `core/StateCodec` | 32-byte NVS checkpoint encoding, schema, and checksum validation | `DryGuardApp` / native tests |
| `sensors/SensorService` | Median-of-5 ADC (`GPIO34`/`GPIO35`, `200 ms`) + AHT25 I2C (`0x38`, `SDA=22/SCL=23`, `2000 ms`) | `DryGuardApp` task |
| `storage/StateStore` | Preferences/NVS reads and writes (`dryguard_v3/state`) | `DryGuardApp` / native tests |
| `iot/BlynkGateway` | Priority PRIMARY <-> FALLBACK Wi-Fi failover, Blynk `V1..V10` (`TMPL662RYRQiX`) | `DryGuardApp` / native tests |
| `diagnostics/Diagnostics` | Reset reason and free/min heap reporting | `setup()` / `DryGuardApp` task |

After initialization, only `DryGuardMotor` calls `AccelStepper` methods. `Application` sends `MotionRequest` via a single-slot queue (`xQueueOverwrite`) carrying the latest complete target state and a monotonic sequence number. `MotorService` publishes `MotorSnapshot` back through a separate single-slot queue so checkpoints wait for sequence acknowledgment (ensuring Power OFF saves the actual post-hold step count).

## Sensors and Edge AI Decision Pipeline

1. **Local sensing (`SensorService`)**:
   - Every `200 ms`, reads a median of 5 12-bit ADC samples (`ADC_11db`) on `GPIO34` (Rain, inverted `4095 -> 1909`, `0.05` deadband) and `GPIO35` (LDR, inverted `3766 -> 2154`).
   - Every `2000 ms`, polls the **AHT25** at I2C `0x38` (`SDA=GPIO22`, `SCL=GPIO23`, 100 kHz) with CRC-8 frame validation, ASAIR init-register recovery (`0x1B/0x1C/0x1E`), and calibrated offsets (`-2.1 °C`, `-10.0 % RH`). On startup, both I2C lines are verified idle-HIGH before calling `Wire.begin()` so a stuck line cannot lock the MCU.
   - Computes `dewPointSpread` and `dryingIndex` (`0..100%`).
2. **Trend buffer & Dual-Tree inference (`EdgeAiEngine`)**:
   - Records a sample every `30 s` into a 20-entry ring buffer (`10 min` window, ~240 B RAM) to compute `dT_10m`, `dRH_10m`, and `dLDR_10m`.
   - When 3-API consensus is valid and fresh (`<= 45 min`), runs the **10-feature Hybrid Decision Tree** (`predict_clothesline_hybrid`); otherwise falls back automatically to the **8-feature Local-Only Decision Tree** (`predict_clothesline_with_conf`).
   - Class mapping: `0 = JEMUR_OPTIMAL` (extend), `1 = WASPADA_PROAKTIF` (retract), `2 = HUJAN_DARURAT` (retract), `3 = MALAM_LEMBAB` (retract, safe startup default).
   - Non-emergency class transitions require `N = 3` consecutive agreements (`kAiHysteresisCount = 3`). If `rainNorm >= 0.35` (`kRainOverrideNorm`), an immediate safety override forces class `2` (`HUJAN_DARURAT`) without waiting for hysteresis.

## Power and Modes

- **`Automatic` (`V9=0` / `mode auto`)**: extends (`4000`) only when sensors are valid, no safety override is active, and `committedClass == 0` (`JEMUR_OPTIMAL`); any other class (`1`, `2`, `3`) or invalid sensor reading retracts (`0`).
- **`Manual` (`V9=1` EXTEND, `V9=2` RETRACT / `mode extend`, `mode retract`)**: commands the motor directly to `4000` or `0`, overriding AI/weather rules until `Automatic` is selected again.
- **`OFF` (`V9=3` / `mode off`)**: holds the motor at its actual step count while retaining saved mode and pending destination.
- Every boot starts **OFF** (`V9=3`) regardless of saved power state, requiring explicit enable after confirming physical rack alignment.

## Storage and Checkpoints

`StateStore` reads and writes only `dryguard_v3/state` (32-byte record with magic, schema version, and checksum). Older namespaces are ignored and left untouched. Checkpoints are written on state changes, motion completion, or every `5 s` during motion when movement exceeds `50` steps; identical records are deduplicated.

## Weather Consensus and Blynk Dashboard

- **3-API Weather (`WeatherService`)**: polls BMKG Publik (`Sumber: BMKG`), Open-Meteo, and MET Norway (`If-Modified-Since` / `304` caching) sequentially every `15 min` (retry every `60 s` on `0/3` failure) using one `WiFiClientSecure` at a time and bounded `< 3 KB` stream buffers with early-exit parsing.
- **Wi-Fi & Blynk (`BlynkGateway`)**: Wi-Fi retries every `10 s` and fails over between `WIFI_SSID` (PRIMARY) and optional `WIFI_FALLBACK_SSID` (FALLBACK), prioritizing PRIMARY whenever fallback drops. Blynk reconnects every `5 s` with a `250 ms` connect timeout.
- All **10 virtual pins (`V1..V10`)** on template **`TMPL662RYRQiX`** are published from `BlynkGateway::publish()` at `1000 ms` intervals with delta filtering and `70 ms` pacing during full initial/reconnect refreshes. Reconnect invalidates the cache so authoritative device state overwrites stale cloud UI values.
