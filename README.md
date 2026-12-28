# AI-TE-103 — Repositori Kecerdasan Buatan (5 Program)

[![Python validation](https://github.com/sar1p/AI-TE-103/actions/workflows/tests.yml/badge.svg)](https://github.com/sar1p/AI-TE-103/actions/workflows/tests.yml)

Repositori mata kuliah **Kecerdasan Buatan** (`BS1TE-48-REG-03 [HUE]`, S1 Teknik Elektro, Telkom University) — **Kelompok 1**:
- **Muhammad Syarif Hidayat Hadari** (`dev1/muhammad-syarif-hidayat-hadari`)
- **Zaedal Musthofa** (`dev2/zaedal-musthofa`)

---

## Navigasi 5 Program Wajib

| # | Program | Lokasi Folder / File | Cara Menjalankan Singkat |
|---|---|---|---|
| **1** | **Fuzzy Logic** (Mamdani, Zero-Order Sugeno, ANFIS) | `fuzzy_logic/`, `app.py` | Jalankan aplikasi Streamlit (`run.bat` / `bash run.sh`) → menu *Fuzzy speed control* |
| **2** | **Search Algorithm** (A*, D* Lite, AD*) | `search_algorithm/`, `app.py` | Jalankan aplikasi Streamlit → menu *Routing / Comparison* |
| **3** | **Multi-Agent System & Diagnostics** (MAS, CBS, Expert System, Bayesian Network) | `multi_agent_system/`, `expert_system/`, `app.py` | Jalankan aplikasi Streamlit → menu *Fleet coordination* / CLI `expert_system` |
| **4** | **Tutorial TensorFlow & Keras** (`y = sin(x)`) | [`program4_tensorflow_keras/`](program4_tensorflow_keras/) | Buka `tutorial_tensorflow_keras_sine.ipynb` di Google Colab → **Runtime → Run all** |
| **5** | **Tugas Besar: Edge AI Proactive Smart Clothesline** (ESP32 + AHT25 + 3 Weather APIs + Dual-Tree ML) | [`program5_tubes_edge_ai/`](program5_tubes_edge_ai/) | Colab: `colab/Tubes_EdgeAI_Clothesline.ipynb` · Firmware: `firmware/` (PlatformIO) |

---

## Panduan Menjalankan Berurutan (Reproducible Demo)

### A. Program 1–3 (Aplikasi Streamlit Utama)
1. **Windows:** double-click `run.bat` (atau jalankan installer PowerShell di bawah). **Linux/macOS:** `bash run.sh`.
   ```powershell
   pip install -r requirements.txt -c constraints.txt
   streamlit run app.py
   ```
2. Uji otomatis seluruh modul Program 1–3 (status terakhir: **`245 passed`**):
   ```bash
   pip install -r requirements-dev.txt -c constraints.txt
   pytest -q
   ```

### B. Program 4 (Google Colab — TensorFlow & Keras Sine)
1. Buka [`program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb`](program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb) di Google Colab.
2. Klik **Runtime → Run all** untuk menjalankan perbandingan **Model 1 (`16 → 1`)** vs **Model 2 (`16 → 16 → 1`)** pada kurva `y = sin(x)` dengan *Gaussian noise*.

### C. Program 5 (Tugas Besar — Colab & Training Dual-Tree ML)
1. Masuk ke folder `program5_tubes_edge_ai/`:
   ```bash
   pip install -r program5_tubes_edge_ai/requirements.txt
   python program5_tubes_edge_ai/colab/train_and_export.py
   ```
2. Atau buka [`program5_tubes_edge_ai/colab/Tubes_EdgeAI_Clothesline.ipynb`](program5_tubes_edge_ai/colab/Tubes_EdgeAI_Clothesline.ipynb) di Google Colab lalu klik **Runtime → Run all** (sudah mencakup uji live **BMKG + Open-Meteo + MET Norway**).
3. Uji client 3 API cuaca gratis (tanpa API key) secara langsung:
   ```bash
   python program5_tubes_edge_ai/colab/weather_apis.py
   ```

### D. Program 5 (Firmware ESP32 + Native Unit Test)
1. Jalankan 46 unit test C++ tanpa hardware (compiler `-std=c++11 -Wall -Wextra -Werror -pedantic`):
   ```bash
   python program5_tubes_edge_ai/firmware/tools/run_tests.py
   ```
2. Build & flash ke ESP32 menggunakan PlatformIO:
   ```bash
   pio run -d program5_tubes_edge_ai/firmware -t upload --upload-port COM3
   ```
3. (Untuk mode Online 3 API + Blynk) Salin `Secrets.example.h` menjadi `Secrets.h` secara lokal (jangan pernah di-commit!) dan isi SSID/Password Wi-Fi (`PRIMARY` + `FALLBACK` opsional) serta token Blynk (`TMPL662RYRQiX`, pin `V1..V10`).
4. Perintah Serial Monitor (`115200` baud): `help`, `status`, `parity`, `weather`, `diag i2c`, `cal rain_dry`, `cal rain_wet`, `cal ldr_dark`, `cal ldr_bright`, `cal aht`, `mode auto|extend|retract|off`.

### E. Program 5 (Skematik Hardware & Slide Presentasi)
- **Skematik Rangkaian (EasyEDA Pro):** [`program5_tubes_edge_ai/hardware/`](program5_tubes_edge_ai/hardware/) — `DryGuard_EdgeAI_Clothesline.pdf`, `DryGuard_EdgeAI_Clothesline.png`, `DryGuard_EdgeAI_Clothesline_BOM.csv`, dan arsip proyek `DryGuard_EdgeAI_Clothesline.zip`.
- **Slide Presentasi & Diagram Alur (Draw.io):** [`program5_tubes_edge_ai/presentation/`](program5_tubes_edge_ai/presentation/) — `Tubes_EdgeAI_Clothesline_Kelompok1.pptx`, `Tubes_EdgeAI_Clothesline_Kelompok1.pdf`, `diagram_alur_implementasi.drawio`, dan `diagram_alur_implementasi.png`.

---

## Ringkasan Tugas Besar — Edge AI Proactive Smart Clothesline

### Arsitektur Hardware & 3 Weather APIs (Dayeuhkolot / Telkom University)
- **Koordinat:** `-6.9733, 107.6303` | **BMKG ADM4:** `32.04.12.2002` (`Dayeuhkolot, Kab. Bandung`)
- **MCU:** ESP32 (`ESP32-D0WD-V3 rev 3.1`, Dual-Core 240 MHz, 4 MB Flash, `min_spiffs.csv`)
- **Pinout Fisik:**
  - Stepper 28BYJ-48 + ULN2003: `GPIO 13, 12, 14, 27` (urutan AccelStepper: `13, 14, 12, 27`)
  - Rain Sensor (`AO`, ADC1, inverted): `GPIO 34` (kalibrasi 20×: `dry=4095`, `wet=1909`, `deadband < 0.05`, override darurat `>= 0.35`)
  - LDR (`AO`, ADC1, inverted): `GPIO 35` (kalibrasi 20×: `dark=3766`, `bright=2154`)
  - **AHT25 (`I2C 0x38`, `3V3`, `GND`):** `SDA = GPIO 22`, `SCL = GPIO 23` (CRC-8 verified, soft-reset `0xBA`, offset `kAhtTempOffsetC = -2.1°C` & `kAhtRhOffsetPct = -10.0%` sejajar konsensus 3-API `81.2%`, polling `>= 2000 ms`, Wi-Fi safe — menggantikan DHT11)
- **3 API Cuaca Gratis Tanpa API Key** (diambil berurutan tiap 15 menit pada Core 1 prio 1 dengan *early-exit* JSON `< 3 KB` agar RAM aman & Core 0 bebas untuk Wi-Fi/TLS):
  1. **BMKG Publik** (`https://www.bmkg.go.id/publik/cuaca/32.04.12.2002`, endpoint resmi TLS 1.2) — **Sumber: BMKG** (kode `60/61 = Hujan Ringan`, `63 = Sedang`, `65/80/95/97 = Lebat/Petir`)
  2. **Open-Meteo** (`api.open-meteo.com/v1/forecast`, payload `~718–900 B`)
  3. **MET Norway / Yr.no** (`api.met.no/weatherapi/locationforecast/2.0/compact`, *early-exit* setelah slot awal dari `~40 KB`)
- **Wi-Fi Priority Failover:** otomatis coba jaringan `PRIMARY` dulu, lalu `FALLBACK` jika `PRIMARY` tidak terdeteksi/putus, dan memprioritaskan kembali ke `PRIMARY` saat `FALLBACK` terputus.
- **Peta Virtual Pins Blynk IoT (`V1..V10`, template `TMPL662RYRQiX`, Free Tier 10 datastream):**
  - `V1`: `temp_c` | `V2`: `rh_pct` | `V3`: `ldr_norm` | `V4`: `rain_norm` | `V5`: `drying_index`
  - `V6`: `ai_class` (`0..3`) | `V7`: `ai_confidence` (`0–100%`) | `V8`: `position_text` | `V9`: `override_mode` (`0=AUTO, 1=EXTEND, 2=RETRACT, 3=OFF`) | `V10`: `weather_consensus` (`3/3 API ... Sumber:BMKG`)

### Dataset & Kontrak Fitur
- **Sumber Data Training:** Gabungan **Open-Meteo Archive API** (ground truth) + **Historical Forecast API** (prakiraan NWP historis `t+1..t+2`) pada **2024-05-01 s.d. 2026-12-20** (**23.065 jam bersih**, split kronologis `70% / 15% / 15%`: Train `16.145` [di-augmentasi noise DHT11 menjadi `48.435`], Val `3.459`, Test `3.461`).
- **Distribusi 4 Kelas:** `C0 JEMUR_OPTIMAL` (`5.631` / `24.41%`), `C1 WASPADA_TARIK_PROAKTIF` *dry-sensor* (`882` / `3.82%`), `C2 HUJAN_DARURAT` (`5.175` / `22.44%`), `C3 MALAM_ATAU_LEMBAB` (`11.377` / `49.33%`).
- **Dual-Tree (`model_edge_ai.h`, total `~1.37 KB`):**
  - **Local-Only (8 fitur):** fallback otomatis saat Wi-Fi/API offline (`0.67 KB`, 11 node, depth 5)
  - **Hybrid 3-API (10 fitur):** lokal 8 fitur + `api_rain_risk` + `api_cloud_cover` (`0.70 KB`, 13 node, depth 5)

### Tabel 1 — Perbandingan Performa 8 Algoritma ML (Test Set Hybrid `n = 3.461`)

| Algoritma | Akurasi | Presisi Macro | Precision C1 | Recall C1 (Dry-Sensor) | Recall C2 (Hujan) | False Alarm C0→C1 | Macro F1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Decision Tree (Modified)** | `0.9584` | `0.8575` | `0.4601` | **`0.8033`** | **`1.0000`** | `11.6%` | **`0.8768`** |
| Logistic Regression | `0.9642` | `0.8761` | `0.5816` | `0.4672` | `1.0000` | `4.1%` | `0.8628` |
| MLP (TinyML 16×16) | `0.9676` | `0.8837` | `0.6133` | `0.3770` | `0.9984` | `2.9%` | `0.8524` |
| Random Forest (100 trees) | **`0.9685`** | `0.8773` | `0.5823` | `0.3770` | `1.0000` | `3.2%` | `0.8511` |
| SVM (RBF) | `0.9668` | **`0.9075`** | **`0.7222`** | `0.3197` | `0.9922` | **`1.5%`** | `0.8451` |
| Decision Tree (Baseline) | `0.9569` | `0.8370` | `0.4262` | `0.4262` | `1.0000` | `6.9%` | `0.8373` |
| Naive Bayes (Gaussian) | `0.8642` | `0.8211` | `0.6081` | `0.3689` | `1.0000` | `2.8%` | `0.7849` |
| KNN (`k=7`) | `0.8997` | `0.7880` | `0.4239` | `0.3197` | `0.8044` | `3.2%` | `0.7672` |

### Tabel 2 — Skor Kelayakan Edge AI (ESP32 @ 240 MHz)
Formula: `Edge Score = 0.60*(F1_Macro*100) + 0.25*SizeScore(512KB) + 0.15*LatencyScore(50ms)`

| Algoritma | Macro F1 | Est. Ukuran Model (KB) | Est. Latensi (ms) | Skor Edge AI | Layak ESP32? |
|---|---:|---:|---:|---:|---|
| **Decision Tree (Modified)** | **`0.8768`** | **`0.70`** (13 node) | **`0.011`** | **`92.57`** | **YA (#1)** |
| Logistic Regression | `0.8628` | `0.73` | `0.018` | `91.73` | YA |
| MLP (TinyML 16×16) | `0.8524` | `47.09` | `0.180` | `88.79` | YA (Butuh TFLM Runtime) |
| Decision Tree (Baseline) | `0.8373` | `30.05` (1.891 node) | `0.034` | `88.76` | YA |
| Naive Bayes (Gaussian) | `0.7849` | `0.83` | `0.045` | `87.04` | YA |
| SVM (RBF) | `0.8451` | `296.86` | `9.788` | `73.27` | TIDAK |
| Random Forest | `0.8511` | `3251.53` | `3.949` | `64.88` | TIDAK |
| KNN (`k=7`) | `0.7672` | `646.93` | `56.557` | `46.03` | TIDAK |

### Ablasi Local-Only vs Hybrid 3-API & Uji Ketahanan Noise DHT11

| Konfigurasi Model | Macro F1 | Precision C1 | Recall C1 | False Alarm C0→C1 |
|---|---:|---:|---:|---:|
| DT Local-Only (Clean) | `0.8034` | `0.2792` | `0.3525` | `11.2%` |
| DT Local-Only (DHT11 Noisy) | `0.7983` | `0.2635` | `0.3607` | `12.2%` |
| **DT Hybrid 3-API (Clean)** | **`0.8768`** | **`0.4601`** | **`0.8033`** | **`11.6%`** |
| **DT Hybrid 3-API (DHT11 Noisy)** | **`0.8769`** | **`0.4608`** | **`0.8197`** | **`11.8%`** |

### Hasil Pengukuran Riil pada Chip ESP32 (`COM3`, `ESP32-D0WD-V3 rev 3.1`)
- **Build & Memori (AHT25 I2C):** RAM `50.764 B` (`15.5%` dari `327.680 B`), Flash `966.693 B` (`49.2%` dari `1.966.080 B` partisi `min_spiffs.csv`, mode `dout @ 40 MHz`).
- **Heap Saat Runtime (Wi-Fi + Blynk + 3 API aktif):** `heap_free = 161.000 B`, `heap_min = 105.320 B` (saat boot awal `249.192 B`, `0` reset, `rst:0x1`).
- **Paritas Inferensi Python vs C `float32`:**
  - Simulasi Test Set: Local-Only **`3.461/3.461` (`100%`)**, Hybrid **`3.461/3.461` (`100%`)**.
  - Langsung di chip ESP32 (`parity`): **`8/8` vektor (`V0..V3` + `H0..H3`) PASS** (`Local_8feat = 0.030 µs/call`, `Hybrid_10feat = 0.030 µs/call`).
- **Status Unit Test C++ Firmware:** **`46/46 PASS`** (Controller `20/20`, Blynk `V1..V10` + Wi-Fi Failover `6/6`, Storage NVS `8/8`, Weather Parsers `4/4`, Edge AI + AHT25 CRC-8 `8/8`).
- **Uji Live Online (Wi-Fi + 3/3 API + Blynk Cloud):**
  - Wi-Fi `PRIMARY` tersambung stabil; **3/3 API cuaca OK** langsung dari ESP32:
    - **BMKG (`www.bmkg.go.id/publik/cuaca/32.04.12.2002`, TLS 1.2):** `T=22.0°C, RH=93%, risk=0.20, cloud=1.00 (Berawan, 3071B)` — **Sumber: BMKG**
    - **Open-Meteo:** `T=21.8°C, RH=93%, risk=0.45, cloud=1.00 (730B)`
    - **MET Norway:** `T=22.1°C, RH=93.6%, risk=0.80, cloud=1.00 (rain, 2559B)`
    - **Konsensus `3/3`:** `risk=0.48, cloud=1.00, T=22.0°C, RH=93.2%`, AI mode **`hybrid=1`** (`JEMUR_OPTIMAL`, confidence `53.0%`).
  - **Blynk Cloud (`DryGuard ESP32`, template `TMPL662RYRQiX`):** status **`Online`** (`ping: 23ms`), seluruh datastream **`V1..V10`** ter-update live (`v1=21.967`, `v2=93.2`, `v3=0.241`, `v4=0.0`, `v6=0`, `v7=53.021`, `v8="SYSTEM OFF"`, `v9=3`, `v10="3/3 API R:48% C:100% Sumber:BMKG"`).
- **Status Uji Fisik Sensor:** Uji live `COM3` membuktikan **AHT25 (`I2C 0x38`, `SDA=22`, `SCL=23`, CRC-8)** **`20/20 OK`** (`T_mean=29.08°C`, `min 28.9`, `max 29.2`, **`RH_mean=77.54%`**, `min 77.5`, `max 77.6`, `dTd=4.34`, `dryIdx=62.7`), **kalibrasi 20× Rain & LDR terkunci** (`rainRaw=1840 → 1.000`, `ldrRaw=2197 → 0.973`), paritas AI di chip **`8/8 PASS`** (`0.026/0.025 µs/call`), Wi-Fi `PRIMARY`, **`3/3` API cuaca** (`BMKG/Open-Meteo/MET Norway`), dan **Blynk `V1..V10` Online (`ping: 22–28ms`)** stabil `0` reset.

---

## Sumber Data Cuaca
- **Sumber: BMKG** (Badan Meteorologi, Klimatologi, dan Geofisika) — `www.bmkg.go.id` / `api.bmkg.go.id`
- **Open-Meteo** — `open-meteo.com`
- **MET Norway / Yr.no** — `api.met.no`

---

## Daftar Pustaka (7 Jurnal Terverifikasi CrossRef & DOI Aktif)

1. Adhidta, F. A., Astawa, I. G. P., & Nadziroh, F. (2026). *IoT-Based Automatic Clothesline System Using ESP8266 with Fuzzy Logic Control and Web-Based Monitoring*. *The Indonesian Journal of Computer Science*. [https://doi.org/10.33022/ijcs.v15i1.5071](https://doi.org/10.33022/ijcs.v15i1.5071)
2. Kustiawan, H. B., Sudibyo, H., & Winarti, D. (2025). *Development of an Automatic Clothesline System Based on Weather Sensors and Telegram Notification*. *bit-Tech*, 8(2), 1357–1366. [https://doi.org/10.32877/bt.v8i2.2900](https://doi.org/10.32877/bt.v8i2.2900)
3. Zulkipli, M. A., Yusof, K. H., Sani, A. A., & Herizal, M. A. (2023). *Development of IoT Based Clothesline using Microcontroller*. *IJMEAS*. [https://doi.org/10.53893/ijmeas.v1i1.217](https://doi.org/10.53893/ijmeas.v1i1.217)
4. Maheswara, I D. G. L., & Al'aziz, A. H. (2025). *Perbandingan Model Machine Learning pada Klasifikasi Curah Hujan di Bogor*. *INTI Nusa Mandiri*, 19(2), 202–210. [https://doi.org/10.33480/inti.v19i2.6296](https://doi.org/10.33480/inti.v19i2.6296)
5. Sulistyowati, I. D., Sunarno, Iqbal, & Syamsuri, K. M. N. (2025). *Application of Feature Selection and Comparative Analysis of Machine Learning Models for Rainfall Prediction in Jakarta*. *JAIC*, 9(5), 2364–2370. [https://doi.org/10.30871/jaic.v9i5.11000](https://doi.org/10.30871/jaic.v9i5.11000)
6. Ali, H. et al. (2026). *Resource-aware edge deployment and trade-off analysis of TinyML classifiers for IoT health monitoring on an ESP32 microcontroller*. *Discover Internet of Things* (Springer). [https://doi.org/10.1007/s43926-026-00477-6](https://doi.org/10.1007/s43926-026-00477-6)
7. Asrowardi, I. et al. (2026). *Design of an Edge-Intelligence Early-Warning System for Waste Odor Using Decision-Tree Classification-Rule Extraction on an ESP32 Microcontroller*. *Bulletin of Network Engineer and Informatics*. [https://doi.org/10.59688/fd5dmk21](https://doi.org/10.59688/fd5dmk21)
