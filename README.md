# AI-TE-103 — Repositori Kecerdasan Buatan (5 Program)

[![Python validation](https://github.com/sar1p/AI-TE-103/actions/workflows/tests.yml/badge.svg)](https://github.com/sar1p/AI-TE-103/actions/workflows/tests.yml)

Repositori mata kuliah **Kecerdasan Buatan** (`BS1TE-48-REG-03 [HUE]`, S1 Teknik Elektro, Telkom University) — **Kelompok 1**:
- **Muhammad Syarif Hidayat Hadari** (`dev1/muhammad-syarif-hidayat-hadari`)
- **Zaedal Musthofa** (`dev2/zaedal-musthofa`)

Repositori firmware ESP32 pendamping (standalone): [`sar1p/DryGuard`](https://github.com/sar1p/DryGuard) (tersinkronisasi ke [`program5_tubes_edge_ai/firmware/`](program5_tubes_edge_ai/firmware/)).

---

## Navigasi 5 Program Wajib

| # | Program | Lokasi Folder / File | Cara Menjalankan Singkat |
|---|---|---|---|
| **1** | **Fuzzy Logic** (Mamdani, Zero-Order Sugeno, ANFIS) | [`fuzzy_logic/`](fuzzy_logic/), [`expert_system/anfis.py`](expert_system/anfis.py), [`app.py`](app.py) | Jalankan aplikasi Streamlit ([`run.bat`](run.bat) / `bash run.sh`) → menu *Fuzzy speed control* |
| **2** | **Search Algorithm** (A*, D* Lite, AD*) | [`search_algorithm/`](search_algorithm/), [`app.py`](app.py) | Jalankan aplikasi Streamlit → menu *Routing / Comparison* |
| **3** | **Multi-Agent System & Diagnostics** (MAS, CBS, Expert System, Bayesian Network) | [`multi_agent_system/`](multi_agent_system/), [`search_algorithm/cbs.py`](search_algorithm/cbs.py), [`expert_system/`](expert_system/), [`app.py`](app.py) | Jalankan aplikasi Streamlit → menu *Fleet coordination* / CLI `python -m expert_system` |
| **4** | **Tutorial TensorFlow & Keras** (`y = sin(x)`) | [`program4_tensorflow_keras/`](program4_tensorflow_keras/) | Buka [`tutorial_tensorflow_keras_sine.ipynb`](program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb) di Google Colab → **Runtime → Run all** |
| **5** | **Tugas Besar: Edge AI Proactive Smart Clothesline** (ESP32 + AHT25 + 3 Weather APIs + Dual-Tree ML + Blynk) | [`program5_tubes_edge_ai/`](program5_tubes_edge_ai/) | Colab: [`Tubes_EdgeAI_Clothesline.ipynb`](program5_tubes_edge_ai/colab/Tubes_EdgeAI_Clothesline.ipynb) · Firmware: [`firmware/`](program5_tubes_edge_ai/firmware/) (PlatformIO) |

---

## Tutorial Setup dari Nol (Step-by-Step Reproducible Setup)

### Prasyarat Sistem
- **Git** (untuk *clone* repositori; opsional jika memakai `install.ps1` / `install.sh` yang mendukung unduh ZIP otomatis)
- **Python 3.12 (64-bit)** (untuk instalasi manual `.venv`; launcher otomatis `run.bat` / `run.sh` dapat menyiapkan runtime Python 3.12 lokal di `.runtime/`)
- **Google Colab** (browser modern, untuk menjalankan notebook Program 4 & Program 5 tanpa setup Python/GPU lokal)
- **PlatformIO CLI / VS Code (PlatformIO IDE)** + compiler **`g++`** (opsional, khusus untuk build/flash firmware ESP32 dan menjalankan 46 unit test C++ Program 5)
- **Akun Blynk Cloud gratis** (`https://blynk.cloud`, opsional, khusus untuk dashboard IoT Web & Mobile HTML Program 5)

### Langkah 0 — Clone Repositori & Aktifkan Virtual Environment (`.venv`)

**Windows (PowerShell):**
```powershell
git clone https://github.com/sar1p/AI-TE-103.git
cd AI-TE-103
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS (Bash/Zsh):**
```bash
git clone https://github.com/sar1p/AI-TE-103.git
cd AI-TE-103
python3.12 -m venv .venv
source .venv/bin/activate
```

### Langkah 1 — Program 1–3 (Aplikasi Streamlit Utama: Fuzzy Logic, Search, MAS & Diagnostics)

#### Opsi A: Launcher & Installer Otomatis (Tanpa Setup Global)
- **Windows (dari repo lokal):** double-click [`run.bat`](run.bat) (atau [`run_demo.bat`](run_demo.bat)) untuk menyiapkan `.venv` Python 3.12 secara lokal, memasang dependensi terkunci, dan membuka Streamlit otomatis di browser.
- **Windows (installer otomatis dari nol via PowerShell):** gunakan [`install.ps1`](install.ps1) untuk meng-clone/mengunduh proyek ke `Downloads\AI-TE-103` lalu menjalankan launcher:
  ```powershell
  powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1
  ```
- **Linux / macOS (dari repo lokal):** jalankan [`run.sh`](run.sh) lewat Terminal (`bash run.sh`), atau buka [`run.command`](run.command) pada clone Git macOS.
- **Linux / macOS (installer otomatis dari nol):** jalankan [`install.sh`](install.sh) (`bash install.sh`) untuk meng-clone/mengunduh proyek ke `~/Downloads/AI-TE-103` lalu menjalankan `run.sh`.
- Rincian opsi launcher (`--verify`, `--setup-only`, `--no-browser`, `--port`): [`docs/WINDOWS_LAUNCHER.md`](docs/WINDOWS_LAUNCHER.md) & [`docs/UNIX_LAUNCHER.md`](docs/UNIX_LAUNCHER.md).

#### Opsi B: Instalasi Manual & Uji Otomatis (`245 passed`)
Di dalam `.venv` yang sudah aktif:
```bash
pip install -r requirements.txt -c constraints.txt
streamlit run app.py
```
Jalankan seluruh unit test Program 1–3 (status terverifikasi: **`245 passed`**):
```bash
pip install -r requirements-dev.txt -c constraints.txt
pytest -q
```
*(Alternatif CLI per modul: `python -m expert_system`, `python -m fuzzy_logic`, `python -m multi_agent_system`, dan `python search_algorithm/main.py`.)*

### Langkah 2 — Program 4 (Tutorial TensorFlow & Keras — `y = sin(x)`)
Panduan ringkas tersedia di [`program4_tensorflow_keras/README.md`](program4_tensorflow_keras/README.md).
1. **Google Colab (Disarankan):** buka [`program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb`](program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb) di Google Colab, lalu klik **Runtime → Run all** untuk menjalankan perbandingan **Model 1 (`16 → 1`)** vs **Model 2 (`16 → 16 → 1`)** pada kurva `y = sin(x)` dengan *Gaussian noise*.
2. **Jalankan Lokal:**
   ```bash
   pip install tensorflow numpy matplotlib notebook
   jupyter notebook program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb
   ```

### Langkah 3 — Program 5 (Colab, Training Dual-Tree ML & 3 Weather APIs)
Dependensi ML Program 5 diisolasi pada [`program5_tubes_edge_ai/requirements.txt`](program5_tubes_edge_ai/requirements.txt) agar tidak bentrok dengan `constraints.txt` milik Program 1–3.
1. **Google Colab (100% *Self-Contained*):** buka [`program5_tubes_edge_ai/colab/Tubes_EdgeAI_Clothesline.ipynb`](program5_tubes_edge_ai/colab/Tubes_EdgeAI_Clothesline.ipynb) di Google Colab, lalu klik **Runtime → Run all** (sudah mencakup uji live **BMKG + Open-Meteo + MET Norway**, training 8 algoritma ML, ablasi Local vs Hybrid + noise, dan ekspor header C `model_edge_ai.h`).
2. **Training & Uji Live 3 API Cuaca Lokal:**
   ```bash
   pip install -r program5_tubes_edge_ai/requirements.txt
   python program5_tubes_edge_ai/colab/train_and_export.py
   python program5_tubes_edge_ai/colab/weather_apis.py
   ```
   Hasil training tersimpan pada [`program5_tubes_edge_ai/colab/model_edge_ai.h`](program5_tubes_edge_ai/colab/model_edge_ai.h), [`program5_tubes_edge_ai/colab/results_summary.json`](program5_tubes_edge_ai/colab/results_summary.json), dan grafik evaluasi pada [`program5_tubes_edge_ai/colab/figures/`](program5_tubes_edge_ai/colab/figures/).

### Langkah 4 — Program 5 (Firmware ESP32 + Hardware Setup)

#### 4.1 Wiring Pinout Fisik ESP32 (`ESP32-D0WD-V3 rev 3.1`)

| Komponen | Pin ESP32 | Catu Daya & Ground | Catatan Kalibrasi & Protokol |
|---|---|---|---|
| **AHT25** (Suhu & Kelembapan, `I2C 0x38`) | `SDA = GPIO 22`, `SCL = GPIO 23` | `VCC = 3V3`, `GND = Common GND` | CRC-8 `0x31`, soft-reset `0xBA`, offset `T = -2.1°C` & `RH = -10.0%` sejajar konsensus 3-API (`81.2%`), polling `>= 2000 ms`, Wi-Fi safe (menggantikan DHT11) |
| **Rain Sensor** (`AO`, ADC1, *inverted*) | `AO = GPIO 34` | `VCC = 3V3`, `GND = Common GND` | Kalibrasi 20×: `dry = 4095`, `wet = 1909`, `deadband < 0.05`, override darurat `>= 0.35` |
| **LDR Sensor** (`AO`, ADC1, *inverted*) | `AO = GPIO 35` | `VCC = 3V3`, `GND = Common GND` | Kalibrasi 20×: `dark = 3766`, `bright = 2154` |
| **Stepper 28BYJ-48 + Driver ULN2003** | `IN1..IN4 = GPIO 13, 12, 14, 27` | `VCC = 5V`, `GND = Common GND` | Urutan `AccelStepper`: `13, 14, 12, 27`; wajib **Common GND** dengan ESP32 dan jangan catu motor dari pin GPIO ESP32 |

#### 4.2 Install PlatformIO CLI
```bash
pip install platformio
```
*(Atau gunakan ekstensi **PlatformIO IDE** di VS Code.)*

#### 4.3 Siapkan `Secrets.h` Lokal (JANGAN Pernah Di-Commit)
Salin [`Secrets.example.h`](program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.example.h) menjadi `Secrets.h` di folder yang sama, lalu isi `WIFI_SSID` / `WIFI_PASSWORD` (opsional `WIFI_FALLBACK_SSID` / `WIFI_FALLBACK_PASSWORD` untuk failover otomatis), `BLYNK_TEMPLATE_ID` (`TMPL662RYRQiX`), dan `BLYNK_AUTH_TOKEN`.

**Windows (PowerShell):**
```powershell
Copy-Item program5_tubes_edge_ai\firmware\firmware\dryguard\src\Secrets.example.h program5_tubes_edge_ai\firmware\firmware\dryguard\src\Secrets.h
git check-ignore program5_tubes_edge_ai\firmware\firmware\dryguard\src\Secrets.h
```

**Linux / macOS:**
```bash
cp program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.example.h program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.h
git check-ignore program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.h
```
*(Aturan `**/Secrets.h` sudah aktif di [`.gitignore`](.gitignore). Jika `Secrets.h` dibiarkan kosong atau tidak dibuat, firmware tetap dapat dikompilasi dan berjalan dalam mode Offline Local-Only AI.)*

#### 4.4 Jalankan 46 Unit Test C++ Tanpa Hardware (`46/46 PASS`)
Membutuhkan `g++` (kompilasi ketat `-std=c++11 -Wall -Wextra -Werror -pedantic`):
```bash
python program5_tubes_edge_ai/firmware/tools/run_tests.py
```

#### 4.5 Build & Flash ke ESP32
```bash
pio run -d program5_tubes_edge_ai/firmware -t upload --upload-port COM3
```
*(Ganti `COM3` sesuai port serial OS Anda, mis. `/dev/ttyUSB0` di Linux atau `/dev/cu.usbserial-*` di macOS. Konfigurasi di [`platformio.ini`](program5_tubes_edge_ai/firmware/platformio.ini) menetapkan partisi `min_spiffs.csv`, **`board_build.flash_mode = dout`**, dan **`board_build.f_flash = 40000000L` (`40 MHz`)** agar boot stabil tanpa loop pada modul flash SPI.)*

#### 4.6 Serial Monitor (`115200` baud) & Daftar Perintah CLI
```bash
pio device monitor --port COM3 --baud 115200
```

| Perintah Serial | Fungsi |
|---|---|
| `help` | Menampilkan seluruh perintah CLI yang tersedia |
| `status` | Menampilkan status motor, pembacaan AHT25/Rain/LDR, konsensus 3 API, keputusan AI, dan memori heap |
| `parity` | Menjalankan uji paritas 8 vektor Dual-Tree (`V0..V3` + `H0..H3`) dan benchmark latensi langsung di chip |
| `weather` | Memicu pengambilan manual 3 API cuaca (BMKG, Open-Meteo, MET Norway) |
| `diag i2c` | Diagnostik bus I2C & pembacaan register sensor AHT25 (`0x38`) |
| `cal rain_dry` / `cal rain_wet` | Kalibrasi 20 sampel ADC sensor hujan kondisi kering / basah |
| `cal ldr_dark` / `cal ldr_bright` | Kalibrasi 20 sampel ADC sensor cahaya LDR kondisi gelap / terang |
| `cal aht` | Uji baca 20 sampel suhu & kelembapan sensor AHT25 |
| `mode auto` / `mode extend` / `mode retract` / `mode off` | Mengatur mode kontrol (`AUTO`, bentangkan manual, tarik manual, atau matikan sistem) |

Panduan detail firmware: [`program5_tubes_edge_ai/firmware/docs/SETUP.md`](program5_tubes_edge_ai/firmware/docs/SETUP.md) · [`program5_tubes_edge_ai/firmware/docs/TROUBLESHOOTING.md`](program5_tubes_edge_ai/firmware/docs/TROUBLESHOOTING.md) · [`program5_tubes_edge_ai/firmware/docs/ARCHITECTURE.md`](program5_tubes_edge_ai/firmware/docs/ARCHITECTURE.md) · [`program5_tubes_edge_ai/firmware/docs/TESTING.md`](program5_tubes_edge_ai/firmware/docs/TESTING.md).

### Langkah 5 — Program 5 (Dashboard Blynk Web & Mobile HTML)
1. Masuk ke **Blynk Console** (`https://blynk.cloud`) → buat template **`DryGuard Edge AI`** (ID template referensi: **`TMPL662RYRQiX`**, paket Free Tier 10 datastream `V1..V10`):

| Virtual Pin | Datastream | Tipe & Rentang | Fungsi & Widget |
|---|---|---|---|
| `V1` | `temp_c` | Double (`0..60 °C`) | Suhu AHT25 (Gauge / Chart) |
| `V2` | `rh_pct` | Double (`0..100 %`) | Kelembapan AHT25 (Gauge / Chart) |
| `V3` | `ldr_norm` | Double (`0..1`) | Intensitas cahaya ternormalisasi |
| `V4` | `rain_norm` | Double (`0..1`) | Indeks basah sensor hujan (`>= 0.35` override darurat) |
| `V5` | `drying_index` | Double (`0..100`) | Indeks kelayakan jemur |
| `V6` | `ai_class` | Integer (`0..3`) | Kelas AI (`0` Optimal, `1` Waspada, `2` Hujan, `3` Malam/Lembab) |
| `V7` | `ai_confidence` | Double (`0..100 %`) | Tingkat keyakinan prediksi AI |
| `V8` | `position_text` | String | Status posisi (`EXTENDED`, `RETRACTED`, `EXTENDING >>`, `<< RETRACTING`, `PARTIAL`, `SYSTEM OFF`) |
| `V9` | `override_mode` | Integer (`0..3`) | Kontrol mode (`0 = AUTO`, `1 = EXTEND`, `2 = RETRACT`, `3 = OFF`) |
| `V10` | `weather_consensus` | String | Ringkasan konsensus 3 API (`3/3 API R:..% C:..% Sumber:BMKG`) |

2. **Blynk Web Dashboard:** susun 11 widget (kartu pembacaan sensor, kontrol mode `V9`, status AI/posisi, dan grafik tren) pada tab *Web Dashboard*.
3. **Blynk Mobile HTML Widget:** pada *Developer Zone → Template `DryGuard Edge AI` → Mobile Dashboard*, tambahkan widget **Custom HTML / WebView**, unggah berkas [`program5_tubes_edge_ai/blynk/dryguard-mobile.html`](program5_tubes_edge_ai/blynk/dryguard-mobile.html), lalu hubungkan seluruh datastream **`V1..V10`** di pengaturan widget. Widget mendukung tema Dark/Light, indikator posisi (`AUTO · EXTENDED / RETRACTED`), konsensus 3 API, dan kontrol mode langsung.

### Langkah 6 — Program 5 (Skematik Hardware EasyEDA Pro & Slide Presentasi)
- **Skematik Rangkaian (EasyEDA Pro):** [`program5_tubes_edge_ai/hardware/`](program5_tubes_edge_ai/hardware/) — [`DryGuard_EdgeAI_Clothesline.pdf`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline.pdf), [`DryGuard_EdgeAI_Clothesline.png`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline.png), [`DryGuard_EdgeAI_Clothesline_BOM.csv`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline_BOM.csv), dan arsip proyek [`DryGuard_EdgeAI_Clothesline.zip`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline.zip).
- **Slide Presentasi (11 Slide) & Diagram Alur (Draw.io):** [`program5_tubes_edge_ai/presentation/`](program5_tubes_edge_ai/presentation/) — [`Tubes_EdgeAI_Clothesline_Kelompok1.pptx`](program5_tubes_edge_ai/presentation/Tubes_EdgeAI_Clothesline_Kelompok1.pptx), [`Tubes_EdgeAI_Clothesline_Kelompok1.pdf`](program5_tubes_edge_ai/presentation/Tubes_EdgeAI_Clothesline_Kelompok1.pdf), [`diagram_alur_implementasi.drawio`](program5_tubes_edge_ai/presentation/diagram_alur_implementasi.drawio), dan [`diagram_alur_implementasi.png`](program5_tubes_edge_ai/presentation/diagram_alur_implementasi.png).

---

## Ringkasan Tugas Besar — Edge AI Proactive Smart Clothesline

### Arsitektur 3 Weather APIs & Failover (Dayeuhkolot / Telkom University)
- **Koordinat:** `-6.9733, 107.6303` | **BMKG ADM4:** `32.04.12.2002` (`Dayeuhkolot, Kab. Bandung`)
- **MCU:** ESP32 (`ESP32-D0WD-V3 rev 3.1`, Dual-Core 240 MHz, 4 MB Flash, `min_spiffs.csv`, `dout @ 40 MHz`)
- **3 API Cuaca Gratis Tanpa API Key** (diambil berurutan tiap 15 menit pada Core 1 prio 1 dengan *early-exit* JSON `< 3 KB` agar RAM aman & Core 0 bebas untuk Wi-Fi/TLS):
  1. **BMKG Publik** (`https://www.bmkg.go.id/publik/cuaca/32.04.12.2002`, endpoint resmi TLS 1.2) — **Sumber: BMKG** (kode `60/61 = Hujan Ringan`, `63 = Sedang`, `65/80/95/97 = Lebat/Petir`)
  2. **Open-Meteo** (`api.open-meteo.com/v1/forecast`, payload `~718–900 B`)
  3. **MET Norway / Yr.no** (`api.met.no/weatherapi/locationforecast/2.0/compact`, *early-exit* setelah slot awal dari `~40 KB`)
- **Wi-Fi Priority Failover:** otomatis mencoba jaringan `PRIMARY` lebih dulu, beralih ke `FALLBACK` jika `PRIMARY` tidak terdeteksi/putus, dan kembali memprioritaskan `PRIMARY` ketika `FALLBACK` terputus.

### Dataset & Kontrak Fitur
- **Sumber Data Training:** Gabungan **Open-Meteo Archive API** (ground truth) + **Historical Forecast API** (prakiraan NWP historis `t+1..t+2`) pada **2024-05-01 s.d. 2026-12-20** (**23.065 jam bersih**, split kronologis `70% / 15% / 15%`: Train `16.145` [di-augmentasi noise DHT11 menjadi `48.435`], Val `3.459`, Test `3.461`).
- **Distribusi 4 Kelas:** `C0 JEMUR_OPTIMAL` (`5.631` / `24.41%`), `C1 WASPADA_TARIK_PROAKTIF` *dry-sensor* (`882` / `3.82%`), `C2 HUJAN_DARURAT` (`5.175` / `22.44%`), `C3 MALAM_ATAU_LEMBAB` (`11.377` / `49.33%`).
- **Dual-Tree (`model_edge_ai.h`, total `~1.37 KB`):**
  - **Local-Only (8 fitur):** `temp_c`, `rh_pct`, `dew_point_spread`, `ldr_norm`, `rain_norm`, `delta_temp_10m`, `delta_rh_10m`, `delta_ldr_10m` — fallback otomatis saat Wi-Fi/API offline (`0.67 KB`, 11 node, depth 5)
  - **Hybrid 3-API (10 fitur):** 8 fitur lokal + `api_rain_risk` + `api_cloud_cover` (`0.70 KB`, 13 node, depth 5)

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

### Hasil Pengukuran Riil & Uji Live End-to-End pada Chip ESP32 (`COM3`, `ESP32-D0WD-V3 rev 3.1`)
- **Build & Memori (AHT25 I2C):** RAM `50.764 B` (`15.5%` dari `327.680 B`), Flash `966.693 B` (`49.2%` dari `1.966.080 B` partisi `min_spiffs.csv`, mode `dout @ 40 MHz`).
- **Heap Runtime (Wi-Fi + Blynk + 3 API aktif):** `heap_free = 161.000 B`, `heap_min = 105.320 B` (`249.192 B` saat boot awal, **`0` reset**, `rst:0x1`).
- **Paritas Inferensi Python vs C `float32`:**
  - Simulasi Test Set: Local-Only **`3.461/3.461` (`100%`)**, Hybrid **`3.461/3.461` (`100%`)**.
  - Langsung di chip ESP32 (`parity`): **`8/8 PASS`** (`V0..V3` + `H0..H3`, `Local_8feat = 0.030 µs/call`, `Hybrid_10feat = 0.030 µs/call`; `0.026/0.025 µs/call` pada uji akhir `COM3`).
- **Status Unit Test Otomatis:**
  - **Firmware C++ Program 5:** **`46/46 PASS`** (Controller `20/20`, Blynk `V1..V10` + Wi-Fi Failover `6/6`, Storage NVS `8/8`, Weather Parsers `4/4`, Edge AI + AHT25 CRC-8 `8/8`).
  - **Suite Python Program 1–3:** **`245 passed`** (`pytest -q`).
- **Uji Fisik Sensor & Aktuator Terkalibrasi (`COM3`):**
  - **AHT25 (`I2C 0x38`, `SDA=22`, `SCL=23`, CRC-8):** uji repeatability `20/20 OK`; setelah kalibrasi offset (`kAhtTempOffsetC = -2.1°C`, `kAhtRhOffsetPct = -10.0%`), pembacaan live **`T = 26.2°C, RH = 81.1%`** sejajar dengan konsensus 3-API Dayeuhkolot **`81.2%`** (BMKG `83%`, Open-Meteo `80%`, MET Norway `80.7%`).
  - **Kalibrasi ADC 20× Rain & LDR terkunci:** `rain 4095 → 1909` (`std = 0.00 / 3.54`), `ldr 3766 → 2154` (`std = 9.23 / 11.01`).
  - **Aktuator Stepper 28BYJ-48 + ULN2003 baru:** terverifikasi berputar normal pada `GPIO 13, 12, 14, 27` dengan status live **`AUTO · EXTENDED / RETRACTED`** (saat kondisi kering cerah: `rain = 0.000`, `ldr = 1.000`, AI `JEMUR_OPTIMAL` confidence `86.6%`, `hybrid = 1`).
- **Uji Live Online 3/3 API & Blynk Cloud (`TMPL662RYRQiX`):**
  - Wi-Fi `PRIMARY` tersambung stabil; **3/3 API cuaca OK** langsung dari ESP32 (**BMKG** `www.bmkg.go.id/publik/cuaca/32.04.12.2002` TLS 1.2 — **Sumber: BMKG**, **Open-Meteo**, dan **MET Norway**).
  - **Blynk Web Dashboard (11 widgets) + Blynk Mobile HTML Widget (`V1..V10`)** berstatus **`Online`** (`ping 22–28 ms`, **`0` reset**).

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
