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

## Tutorial Lengkap untuk Pemula dari Nol (Tinggal Ikuti Satu per Satu)

> **Jangan bingung kalau baru pertama kali.** Panduan ini ditulis pelan-pelan dari nol, anggap saja belum pernah pakai Git, Python, Terminal, Google Colab, ESP32, atau Blynk sama sekali. Cukup ikuti langkahnya **berurutan dari atas ke bawah**.
>
> - Kalau **cuma mau demo program di laptop / browser** → cukup ikuti **Langkah 0 sampai Langkah 4** (+ **Langkah 7** untuk buka slide & skematik).
> - Kalau **mau rakit & nyalakan alat fisik ESP32 + aplikasi HP Blynk** → lanjutkan ke **Langkah 5 dan Langkah 6**.

---

### Langkah 0 — Pasang Alat Dasar di Laptop (Lewati Kalau Sudah Punya)

#### 0.1 Pasang Git (alat untuk mengunduh proyek dari GitHub)
1. Buka browser (Chrome / Edge), lalu buka alamat: `https://git-scm.com/downloads`.
2. Klik tombol **Download** sesuai sistem laptop Anda (**Windows**, **macOS**, atau **Linux**).
3. Di Windows, buka file installer `.exe` yang selesai diunduh.
4. Klik **Next** terus sampai muncul tombol **Install** → klik **Install** → tunggu selesai → klik **Finish**. *(Semua pilihan bawaan biarkan saja, tidak perlu diubah.)*

#### 0.2 Pasang Python 3.12 (bahasa pemrograman untuk menjalankan aplikasi)
1. Buka alamat: `https://www.python.org/downloads/`.
2. Cari dan unduh **Python seri 3.12** (contoh: `3.12.x`).
3. Buka file installer yang sudah diunduh.
4. **SANGAT PENTING (Windows):** sebelum menekan tombol install, **WAJIB centang kotak paling bawah bertuliskan `Add python.exe to PATH`**.
   - *Kenapa wajib dicentang?* Kalau lupa dicentang, nanti saat Anda ketik `python`, komputer akan bingung dan muncul error *"python is not recognized"*.
5. Klik **Install Now** → tunggu sampai muncul tulisan **Setup was successful** → klik **Close**.

#### 0.3 Cara Membuka Terminal & Mengecek Pemasangan Berhasil
"Terminal" adalah kotak layar tempat kita menempelkan perintah teks lalu menekan **Enter**:
- **Di Windows:** tekan tombol **Windows** di keyboard → ketik `PowerShell` → klik aplikasi **Windows PowerShell**.
- **Di macOS:** tekan tombol **Cmd + Spasi** → ketik `Terminal` → tekan **Enter**.
- **Di Linux:** tekan **Ctrl + Alt + T**.

Sekarang ketik dua perintah ini satu per satu (setiap selesai satu baris, tekan **Enter**):
```text
git --version
python --version
```
- **Tanda berhasil:** muncul tulisan versi, misalnya `git version 2.4x.x` dan `Python 3.12.x`.
- **Kalau `python` tidak dikenali di Windows:** coba ketik `py -3.12 --version`. Kalau tetap gagal, pasang ulang Python 3.12 dan pastikan kotak **`Add python.exe to PATH`** sudah dicentang.

---

### Langkah 1 — Unduh Folder Proyek `AI-TE-103` ke Laptop (Pilih Salah Satu Cara)

#### Cara A — Paling Gampang (Download ZIP, Tanpa Ketik Perintah)
1. Buka browser ke: `https://github.com/sar1p/AI-TE-103`.
2. Klik tombol hijau **`<> Code`** di sebelah kanan atas daftar file.
3. Klik **`Download ZIP`** dan tunggu unduhan selesai.
4. Buka folder **Downloads** di komputer Anda.
5. Klik kanan file **`AI-TE-103-main.zip`** → pilih **`Extract All...`** → klik **`Extract`**.
6. Sekarang Anda punya folder **`AI-TE-103-main`** di dalam **Downloads**. *(Kalau membuka folder ini, di dalamnya harus terlihat file `app.py`, `run.bat`, dan `README.md`.)*

#### Cara B — Pakai Git di Terminal (Lebih Rapi)
1. Buka **PowerShell** (Windows) atau **Terminal** (macOS/Linux).
2. Ketik perintah ini **satu baris demi satu baris**, lalu tekan **Enter** setiap barisnya:

```bash
cd Downloads
git clone https://github.com/sar1p/AI-TE-103.git
cd AI-TE-103
```

3. Cek isi foldernya:
   - **Windows PowerShell:** ketik `dir` lalu **Enter**.
   - **macOS / Linux:** ketik `ls` lalu **Enter**.
4. **Tanda berhasil:** terlihat file **`app.py`**, **`run.bat`**, **`README.md`**, serta folder **`program4_tensorflow_keras`** dan **`program5_tubes_edge_ai`**.

---

### Langkah 2 — Menjalankan Program 1, 2, dan 3 (Aplikasi Web Streamlit)

Program 1 (**Fuzzy Logic**), Program 2 (**Search Algorithm**), dan Program 3 (**Multi-Agent System & Diagnostics**) sudah digabung jadi satu aplikasi web interaktif di [`app.py`](app.py).

#### Cara A — Paling Mudah (Otomatis, Tinggal Klik 2×)
- **Windows (kalau sudah punya foldernya dari Langkah 1):**
  1. Buka folder `AI-TE-103` (atau `AI-TE-103-main`) di **File Explorer**.
  2. Cari file bernama **[`run.bat`](run.bat)** (atau **[`run_demo.bat`](run_demo.bat)**).
  3. **Klik 2×** file tersebut.
  4. Akan muncul jendela hitam. **Jangan ditutup dulu!** Pertama kali dijalankan, dia otomatis menyiapkan Python 3.12 dan mengunduh paket (butuh internet, tunggu ±1–3 menit).
  5. Kalau sudah selesai, **browser akan terbuka sendiri** menampilkan aplikasi di `http://localhost:8501`.
- **Windows (installer otomatis dari nol lewat PowerShell):**
  Kalau Anda menjalankan skrip **[`install.ps1`](install.ps1)** di dalam folder proyek, skrip ini otomatis mengunduh proyek ke `Downloads\AI-TE-103` lalu menjalankan launcher:
  ```powershell
  powershell -NoProfile -ExecutionPolicy Bypass -File .\install.ps1
  ```
- **macOS / Linux:**
  1. Buka Terminal di dalam folder `AI-TE-103`.
  2. Ketik `bash run.sh` lalu tekan **Enter** (di macOS bisa juga buka file **[`run.command`](run.command)** pada hasil `git clone`).
  3. Kalau mau install otomatis dari nol ke `~/Downloads/AI-TE-103`, jalankan `bash install.sh` dari dalam folder proyek.

**Cara memakai aplikasi setelah browser terbuka:**
- Lihat **menu samping kiri (sidebar)**:
  - **Program 1 (Fuzzy Logic):** pilih menu *Fuzzy speed control* untuk mengatur jarak aman dan baterai lalu melihat perubahan kecepatan robot.
  - **Program 2 (Search Algorithm):** pilih menu *Routing / Comparison* untuk melihat perbandingan rute A*, D* Lite, dan AD*.
  - **Program 3 (Multi-Agent System & Diagnostics):** pilih menu *Fleet coordination* untuk simulasi koordinasi robot + diagnosa kerusakan.
- **Cara mematikan aplikasi kalau sudah selesai:** klik jendela hitam Terminal/PowerShell yang tadi terbuka, lalu tekan **`Ctrl + C`** (atau cukup tutup jendelanya).

#### Cara B — Manual (Untuk yang Mau Coba Perintah & Cek 245 Tes Otomatis)
Kita akan membuat **`.venv`**, yaitu *"kamar khusus"* untuk library Python proyek ini supaya tidak bertabrakan dengan program lain di laptop Anda.

1. Pastikan Terminal berada di dalam folder `AI-TE-103` (terlihat file `app.py`).
2. Buat dan aktifkan `.venv`:

**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```
> **Kalau muncul tulisan merah *"running scripts is disabled on this system"* di Windows:**
> Jalankan perintah ini sekali saja, lalu tekan **`Y`** dan **Enter**, kemudian ulangi baris `.\.venv\Scripts\Activate.ps1`:
> ```powershell
> Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
> ```

**Linux / macOS (Terminal):**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

3. **Tanda `.venv` sudah aktif:** di paling kiri baris tempat mengetik muncul tulisan **`(.venv)`**.
4. Pasang semua library yang dibutuhkan lalu jalankan aplikasi:
```bash
pip install -r requirements.txt -c constraints.txt
streamlit run app.py
```
5. *(Opsional)* Jalankan **245 tes otomatis** untuk memastikan semua modul Program 1–3 bebas error:
```bash
pip install -r requirements-dev.txt -c constraints.txt
pytest -q
```
   - **Tanda berhasil:** baris paling bawah menampilkan **`245 passed`**.
6. *(Opsional)* Menjalankan lewat mode teks (CLI): `python -m expert_system`, `python -m fuzzy_logic`, `python -m multi_agent_system`, dan `python search_algorithm/main.py`.
7. Panduan opsi tambahan launcher (`--verify`, `--setup-only`, `--no-browser`, `--port`): [`docs/WINDOWS_LAUNCHER.md`](docs/WINDOWS_LAUNCHER.md) & [`docs/UNIX_LAUNCHER.md`](docs/UNIX_LAUNCHER.md).

---

### Langkah 3 — Menjalankan Program 4 (Google Colab: Tutorial TensorFlow & Keras `y = sin(x)`)

> **Sekadar info biar tidak salah paham:** **TensorFlow & Keras** adalah library Python untuk latihan *neural network* memprediksi kurva `y = sin(x)` — dipakai **khusus di Program 4** ini saja, **bukan** di alat jemuran ESP32 (Program 5 memakai Decision Tree murni C++).

Panduan ringkas khusus folder ini juga tersedia di [`program4_tensorflow_keras/README.md`](program4_tensorflow_keras/README.md).

#### Cara 1 — Google Colab (Paling Gampang, Tidak Perlu Install Apa-Apa!)
1. Buka browser (Chrome / Edge) dan **login akun Google (Gmail)** Anda.
2. Buka alamat: `https://colab.research.google.com/`.
3. Di kotak pop-up yang muncul, klik tab **`GitHub`** (kalau pop-up tertutup, klik menu atas **`File` → `Open notebook`** → tab **`GitHub`**).
4. Tempel link ini ke kotak pencarian, lalu tekan **Enter**:
   ```text
   https://github.com/sar1p/AI-TE-103
   ```
5. Akan muncul daftar file `.ipynb`. Klik file:
   **[`program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb`](program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb)**.
6. Setelah notebook terbuka, klik menu atas **`Runtime`** → **`Run all`**.
7. Jika muncul peringatan *"Warning: This notebook was not authored by Google"*, klik saja tombol **`Run anyway`**.
8. **Tunggu ±1–2 menit** tanpa menutup tab.
9. **Tanda berhasil:** di sebelah kiri setiap kotak kode muncul **centang hijau**, dan di bagian bawah keluar grafik perbandingan **Model 1 (`16 → 1`)** vs **Model 2 (`16 → 16 → 1`)** pada kurva `y = sin(x)`.

#### Cara 2 — Upload Manual ke Colab atau Jalankan Lokal di Laptop
- **Upload manual ke Colab:** buka `https://colab.research.google.com/` → tab **`Upload`** → pilih file `program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb` dari folder hasil ekstrak Langkah 1 → klik **`Runtime` → `Run all`**.
- **Jalankan lokal di laptop** (tanpa browser Colab):
  ```bash
  pip install tensorflow numpy matplotlib notebook
  jupyter notebook program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb
  ```
  Setelah browser terbuka, klik menu **`Cell` / `Run` → `Run All Cells`**.

---

### Langkah 4 — Menjalankan Program 5 Bagian AI / ML (Google Colab: 8 Algoritma + 3 API Cuaca)

Folder ini berisi pelatihan AI jemuran pintar (**Dual-Tree Decision Tree**), perbandingan 8 algoritma, data cuaca Dayeuhkolot 2024–2026, dan uji live 3 API cuaca gratis (**BMKG, Open-Meteo, MET Norway**).

#### Cara 1 — Google Colab (Paling Gampang & 100% Lengkap Sendiri)
1. Buka `https://colab.research.google.com/` (pastikan sudah login Gmail).
2. Klik tab **`GitHub`** (atau menu **`File` → `Open notebook` → `GitHub`**).
3. Tempel `https://github.com/sar1p/AI-TE-103` → tekan **Enter**.
4. Klik file:
   **[`program5_tubes_edge_ai/colab/Tubes_EdgeAI_Clothesline.ipynb`](program5_tubes_edge_ai/colab/Tubes_EdgeAI_Clothesline.ipynb)**.
5. Klik menu atas **`Runtime`** → **`Run all`**.
6. Jika muncul peringatan Google, klik **`Run anyway`**.
7. **Tunggu ±2–3 menit.** Hasil yang akan muncul otomatis di layar:
   - Pengambilan data live dari **3 API cuaca** (**BMKG**, **Open-Meteo**, **MET Norway**).
   - Tabel perbandingan performa **8 algoritma ML** dan skor kelayakan Edge AI.
   - Grafik distribusi kelas, *feature importance*, *confusion matrix*, dan benchmark.
   - Pembuatan file model C++ **[`model_edge_ai.h`](program5_tubes_edge_ai/colab/model_edge_ai.h)** siap ditanam ke ESP32.

#### Cara 2 — Jalankan Lokal di Laptop (Pakai `.venv-ml` Terpisah)
Library ML Program 5 diisolasi pada [`program5_tubes_edge_ai/requirements.txt`](program5_tubes_edge_ai/requirements.txt) supaya tidak mengganggu versi paket Program 1–3.

**Windows (PowerShell):**
```powershell
python -m venv .venv-ml
.\.venv-ml\Scripts\Activate.ps1
pip install -r program5_tubes_edge_ai/requirements.txt
python program5_tubes_edge_ai/colab/train_and_export.py
python program5_tubes_edge_ai/colab/weather_apis.py
```

**Linux / macOS (Terminal):**
```bash
python3.12 -m venv .venv-ml
source .venv-ml/bin/activate
pip install -r program5_tubes_edge_ai/requirements.txt
python program5_tubes_edge_ai/colab/train_and_export.py
python program5_tubes_edge_ai/colab/weather_apis.py
```

- File hasil training & grafik tersimpan di: [`program5_tubes_edge_ai/colab/model_edge_ai.h`](program5_tubes_edge_ai/colab/model_edge_ai.h), [`program5_tubes_edge_ai/colab/results_summary.json`](program5_tubes_edge_ai/colab/results_summary.json), dan [`program5_tubes_edge_ai/colab/figures/`](program5_tubes_edge_ai/colab/figures/).

---

### Langkah 5 — Merakit Alat & Mengunggah Firmware Program 5 ke ESP32 (Dari Nol)

> **Catatan:** Langkah ini hanya perlu kalau Anda ingin menyalakan alat fisik ESP32. Kalau hanya ingin presentasi atau melihat kode saja, lewati ke **Langkah 7**.

#### 5.1 Siapkan Komponen Fisik
- 1× Board **ESP32 DevKit (`ESP32-D0WD-V3 rev 3.1`)**
- 1× Kabel **Micro-USB DATA** *(pastikan kabel bisa transfer data, bukan kabel cas HP abal-abal yang tidak terbaca komputer)*
- 1× Sensor **AHT25** (suhu & kelembapan, jalur I2C `0x38`)
- 1× **Rain Sensor (MH-RD)** + modul komparatornya
- 1× Sensor **LDR** (sensor cahaya) + modulnya
- 1× **Motor Stepper 28BYJ-48** + **Driver ULN2003**
- 1× Adaptor / catu daya **5V eksternal** untuk motor + kabel jumper secukupnya

*(Lihat gambar rangkaian lengkap di [`DryGuard_EdgeAI_Clothesline.png`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline.png) dan daftar komponen di [`DryGuard_EdgeAI_Clothesline_BOM.csv`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline_BOM.csv).)*

#### 5.2 Colok Kabel (Wiring) Satu per Satu
> **PERINGATAN KESELAMATAN:** **Cabut dulu kabel USB ESP32 dari laptop** sebelum mencolok kabel jumper apa pun supaya tidak korsleting!

| Komponen | Kaki di Modul | Sambungkan ke ESP32 / Catu | Peringatan Penting |
|---|---|---|---|
| **AHT25** (`I2C 0x38`) | `VCC` / `GND` / `SDA` / `SCL` | `3V3` / `GND` / **`GPIO 22`** / **`GPIO 23`** | **WAJIB `3V3` (jangan `5V`!)**; CRC-8 `0x31`, soft-reset `0xBA`, offset `T = -2.1°C` & `RH = -10.0%` sejajar konsensus 3-API (`81.2%`), polling `>= 2000 ms` |
| **Rain Sensor** (`MH-RD`) | `VCC` / `GND` / **`AO`** | `3V3` / `GND` / **`GPIO 34`** | Pakai pin **`AO` (Analog Out), BUKAN `DO`**; kalibrasi 20×: `dry = 4095`, `wet = 1909`, `deadband < 0.05`, override darurat `>= 0.35` |
| **LDR Sensor** | `VCC` / `GND` / **`AO`** | `3V3` / `GND` / **`GPIO 35`** | Pakai pin **`AO` (Analog Out), BUKAN `DO`**; kalibrasi 20×: `dark = 3766`, `bright = 2154` |
| **ULN2003 + 28BYJ-48** | `IN1, IN2, IN3, IN4` | **`GPIO 13, 12, 14, 27`** | Urutan `AccelStepper`: `13, 14, 12, 27`; colok soket putih 28BYJ-48 ke papan ULN2003 |
| **Catu Motor ULN2003** | `+` dan `-` | **`5V` eksternal** dan **Common `GND`** | **WAJIB sambungkan `GND` adaptor 5V ke `GND` ESP32 (Common GND)**; jangan ambil daya motor dari pin GPIO ESP32 |

#### 5.3 Colok ESP32 ke Laptop & Cari Nomor Port (`COM3`, dll.)
1. Colok kabel Micro-USB data dari ESP32 ke laptop.
2. **Di Windows:**
   - Klik kanan tombol **Start (Windows)** → pilih **`Device Manager`**.
   - Klik panah kecil di sebelah **`Ports (COM & LPT)`**.
   - Catat angka di samping tulisan **Silicon Labs CP210x** atau **USB-SERIAL CH340**, misalnya **`COM3`** atau **`COM5`**.
   - *Kalau menu `Ports` tidak muncul:* (a) coba ganti kabel USB ke kabel data yang bagus, atau (b) install driver **CP2102** (Silicon Labs) / **CH340** sesuai tulisan kecil pada chip dekat colokan USB ESP32.
3. **Di Linux / macOS:** buka Terminal lalu ketik `ls /dev/ttyUSB*` (Linux) atau `ls /dev/cu.usbserial*` (macOS).

#### 5.4 Pasang PlatformIO CLI (Alat untuk Mengirim Kode ke ESP32)
Di Terminal (boleh di luar `.venv` atau di dalam `.venv`), ketik:
```bash
pip install platformio
pio --version
```
- **Tanda berhasil:** muncul tulisan versi, misalnya `PlatformIO Core, version 6.x.x`. *(Pengguna VS Code juga bisa memasang ekstensi **PlatformIO IDE**.)*

#### 5.5 Buat File Rahasia `Secrets.h` (JANGAN Pernah Di-upload ke GitHub!)
File [`Secrets.example.h`](program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.example.h) adalah contoh kosong. Kita salin menjadi **`Secrets.h`** di folder yang sama:

- **Cara Gampang (File Explorer):** buka folder `AI-TE-103\program5_tubes_edge_ai\firmware\firmware\dryguard\src\` → klik `Secrets.example.h` → **Copy (`Ctrl + C`)** → **Paste (`Ctrl + V`)** → ganti namanya menjadi **`Secrets.h`** → buka dengan Notepad.
- **Atau lewat Windows PowerShell:**
  ```powershell
  Copy-Item program5_tubes_edge_ai\firmware\firmware\dryguard\src\Secrets.example.h program5_tubes_edge_ai\firmware\firmware\dryguard\src\Secrets.h
  ```
- **Atau lewat Linux / macOS:**
  ```bash
  cp program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.example.h program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.h
  ```

Isi bagian di dalam tanda kutip pada `Secrets.h`:
- `WIFI_SSID` → nama Wi-Fi rumah/hotspot Anda (**WAJIB frekuensi 2.4 GHz**, ESP32 tidak bisa 5 GHz).
- `WIFI_PASSWORD` → password Wi-Fi tersebut.
- `WIFI_FALLBACK_SSID` & `WIFI_FALLBACK_PASSWORD` → *(opsional)* nama & password hotspot HP cadangan kalau Wi-Fi utama hilang.
- `BLYNK_TEMPLATE_ID` → isi `TMPL662RYRQiX` (atau ID template baru Anda dari Langkah 6).
- `BLYNK_AUTH_TOKEN` → token rahasia perangkat dari Langkah 6. *(Kalau baru mau uji offline tanpa Wi-Fi/Blynk, biarkan kosong `""` — ESP32 tetap jalan dalam mode **Local-Only AI**!)*

Pastikan Git tidak akan meng-upload `Secrets.h` (aturan `**/Secrets.h` sudah ada di [`.gitignore`](.gitignore)):
```bash
git check-ignore program5_tubes_edge_ai/firmware/firmware/dryguard/src/Secrets.h
```
- **Tanda aman:** path file `Secrets.h` dicetak kembali di layar (artinya sudah diabaikan oleh Git).

#### 5.6 *(Opsional)* Uji 46 Tes Otomatis C++ Tanpa Alat
Kalau laptop Anda punya compiler `g++`, Anda bisa menguji logika firmware tanpa mencolok ESP32:
```bash
python program5_tubes_edge_ai/firmware/tools/run_tests.py
```
- **Tanda berhasil:** semua tes hijau **`46/46 PASS`**.

#### 5.7 Kirim (Flash) Kode ke ESP32
Di Terminal (dari dalam folder `AI-TE-103`), jalankan (ganti **`COM3`** dengan nomor port dari Langkah 5.3):
```bash
pio run -d program5_tubes_edge_ai/firmware -t upload --upload-port COM3
```
- Pertama kali build mungkin butuh ±2–5 menit karena PlatformIO mengunduh paket ESP32 otomatis.
- **Tips kalau macet di tulisan `Connecting....._____.....`:** tekan dan tahan tombol kecil bertuliskan **`BOOT`** di board ESP32 selama ±2 detik, lalu lepas saat persen upload mulai jalan.
- **Tanda berhasil:** muncul tulisan hijau **`[SUCCESS]`** dan **`Hash of data verified`**.
- *(Info teknis: file [`platformio.ini`](program5_tubes_edge_ai/firmware/platformio.ini) sudah mengunci partisi `min_spiffs.csv`, **`board_build.flash_mode = dout`**, dan **`board_build.f_flash = 40000000L` (`40 MHz`)** agar chip ESP32 stabil tanpa restart terus-menerus.)*

#### 5.8 Cek ESP32 Lewat Serial Monitor (`115200` baud)
Jalankan perintah ini (ganti `COM3` sesuai port Anda):
```bash
pio device monitor --port COM3 --baud 115200
```
> **Penting saat baru nyala:** demi keamanan supaya motor tidak langsung berputar mendadak, ESP32 **sengaja mulai dalam kondisi `SYSTEM OFF`**. Setelah layar Serial Monitor muncul, ketik perintah ini **berurutan** lalu tekan **Enter**:
> 1. `status` → lihat pembacaan suhu AHT25, cahaya LDR, hujan, dan sisa memori.
> 2. `parity` → pastikan tertulis **`8/8 PASS`** (bukti AI di chip ESP32 sama persis dengan Python).
> 3. `weather` → cek koneksi ke 3 API cuaca (BMKG, Open-Meteo, MET Norway).
> 4. `mode auto` → nyalakan mode pintar otomatis agar jemuran mengikuti keputusan Edge AI!

**Daftar Lengkap Perintah Serial Monitor:**

| Perintah | Kegunaan Singkat |
|---|---|
| `help` | Tampilkan semua perintah yang tersedia |
| `status` | Lihat status motor, sensor AHT25/Rain/LDR, konsensus 3 API, keputusan AI, dan memori |
| `parity` | Uji kecocokan AI C++ di chip vs Python (`V0..V3` + `H0..H3`) |
| `weather` | Paksa ambil ulang data 3 API cuaca sekarang juga |
| `diag i2c` | Cek kabel dan alamat sensor AHT25 (`0x38`) di jalur I2C |
| `cal rain_dry` / `cal rain_wet` | Kalibrasi ulang sensor hujan saat kering / basah (20× baca) |
| `cal ldr_dark` / `cal ldr_bright` | Kalibrasi ulang sensor cahaya saat gelap / terang (20× baca) |
| `cal aht` | Uji baca ulang 20 sampel suhu & kelembapan AHT25 |
| `mode auto` / `mode extend` / `mode retract` / `mode off` | Pilih mode: Otomatis AI / Bentangkan / Tarik / Matikan sistem |

*(Cara keluar dari Serial Monitor: tekan **`Ctrl + C`**.)*

Panduan teknis lebih lengkap: [`SETUP.md`](program5_tubes_edge_ai/firmware/docs/SETUP.md) · [`TROUBLESHOOTING.md`](program5_tubes_edge_ai/firmware/docs/TROUBLESHOOTING.md) · [`ARCHITECTURE.md`](program5_tubes_edge_ai/firmware/docs/ARCHITECTURE.md) · [`TESTING.md`](program5_tubes_edge_ai/firmware/docs/TESTING.md).

---

### Langkah 6 — Pasang Dashboard Web & Aplikasi HP di Blynk IoT (Klik demi Klik)

1. **Daftar Akun Gratis:** buka `https://blynk.cloud` → klik **Create new account** → masukkan email & ikuti verifikasi di inbox → login.
2. **Buat Template Baru:**
   - Klik menu kiri **`Developer Zone`** (ikon kunci pas) → **`My Templates`** → klik tombol hijau **`+ New Template`**.
   - Isi: **Name** = `DryGuard Edge AI`, **Hardware** = `ESP32`, **Connection Type** = `WiFi` → klik **`Done`**.
   - *(ID template referensi proyek ini adalah `TMPL662RYRQiX`.)*
3. **Buat 10 Jalur Data (Datastreams `V1` sampai `V10`):**
   - Di dalam template tadi, klik tab **`Datastreams`** → klik **`+ New Datastream`** → pilih **`Virtual Pin`**.
   - Ulangi langkah itu untuk membuat **10 pin** persis seperti tabel ini (lalu klik **`Create`** tiap pin):

| Virtual Pin | Name | Data Type & Range | Fungsi di Layar |
|---|---|---|---|
| `V1` | `temp_c` | Double (`0..60 °C`) | Suhu AHT25 (Gauge / Chart) |
| `V2` | `rh_pct` | Double (`0..100 %`) | Kelembapan AHT25 (Gauge / Chart) |
| `V3` | `ldr_norm` | Double (`0..1`) | Intensitas cahaya (`0` gelap, `1` terang) |
| `V4` | `rain_norm` | Double (`0..1`) | Tingkat basah hujan (`>= 0.35` tarik darurat) |
| `V5` | `drying_index` | Double (`0..100`) | Indeks kelayakan menjemur |
| `V6` | `ai_class` | Integer (`0..3`) | Kelas AI (`0` Optimal, `1` Waspada, `2` Hujan, `3` Malam/Lembab) |
| `V7` | `ai_confidence` | Double (`0..100 %`) | Tingkat keyakinan prediksi AI |
| `V8` | `position_text` | String | Status posisi (`EXTENDED`, `RETRACTED`, `EXTENDING >>`, `<< RETRACTING`, `PARTIAL`, `SYSTEM OFF`) |
| `V9` | `override_mode` | Integer (`0..3`) | Tombol mode (`0 = AUTO`, `1 = EXTEND`, `2 = RETRACT`, `3 = OFF`) |
| `V10` | `weather_consensus` | String | Ringkasan konsensus 3 API (`3/3 API R:..% C:..% Sumber:BMKG`) |

4. **Buat Perangkat & Salin Token ke ESP32:**
   - Klik menu kiri **`Devices`** (ikon kaca pembesar) → **`+ New Device`** → pilih **`From Template`**.
   - Pilih Template **`DryGuard Edge AI`** → klik **`Create`**.
   - Salin dua baris kode (`BLYNK_TEMPLATE_ID` dan `BLYNK_AUTH_TOKEN`) ke file **`Secrets.h`** pada Langkah 5.5 → upload ulang firmware (Langkah 5.7).
   - **Tanda berhasil:** di halaman `Devices`, status perangkat berubah jadi titik hijau **`Online`**.
5. **Atur Tampilan Laptop (Web Dashboard):**
   - Kembali ke **`My Templates` → `DryGuard Edge AI` → tab `Web Dashboard`** → klik **`Edit`**.
   - Seret (*drag & drop*) 11 widget (Gauge/Label untuk `V1–V8`, `V10`; Segmented Switch untuk `V9`; Chart untuk riwayat suhu/kelembapan) → klik **`Save And Apply`**.
6. **Pasang Tampilan HP (Custom Mobile HTML Widget):**
   - Install aplikasi **`Blynk IoT`** di Play Store (Android) atau App Store (iPhone) → login akun yang sama.
   - Di browser laptop (`blynk.cloud`), buka **`Developer Zone` → `Widget Library` / `Assets` → `My Widgets`**.
   - Buat widget HTML baru dan unggah file **[`program5_tubes_edge_ai/blynk/dryguard-mobile.html`](program5_tubes_edge_ai/blynk/dryguard-mobile.html)**.
   - Di aplikasi **Blynk IoT** di HP, aktifkan **Developer Mode** (menu profil → *Developer Mode*) → buka perangkat → klik ikon kunci pas → tambahkan Custom HTML widget tersebut → hubungkan **semua datastream `V1` sampai `V10`** di pengaturan widget → simpan.
   - Tampilan HP sekarang otomatis punya tema Dark/Light, status posisi `AUTO · EXTENDED / RETRACTED`, ringkasan 3 API, dan tombol kontrol mode langsung.

---

### Langkah 7 — Membuka Skematik Rangkaian & Slide Presentasi

- **Skematik Rangkaian (EasyEDA Pro):** buka folder [`program5_tubes_edge_ai/hardware/`](program5_tubes_edge_ai/hardware/)
  - PDF siap cetak: [`DryGuard_EdgeAI_Clothesline.pdf`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline.pdf)
  - Gambar PNG: [`DryGuard_EdgeAI_Clothesline.png`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline.png)
  - Daftar komponen (BOM): [`DryGuard_EdgeAI_Clothesline_BOM.csv`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline_BOM.csv)
  - Proyek asli EasyEDA Pro: [`DryGuard_EdgeAI_Clothesline.zip`](program5_tubes_edge_ai/hardware/DryGuard_EdgeAI_Clothesline.zip)
- **Slide Presentasi (11 Slide) & Diagram Alur (Draw.io):** buka folder [`program5_tubes_edge_ai/presentation/`](program5_tubes_edge_ai/presentation/)
  - PowerPoint: [`Tubes_EdgeAI_Clothesline_Kelompok1.pptx`](program5_tubes_edge_ai/presentation/Tubes_EdgeAI_Clothesline_Kelompok1.pptx)
  - Versi PDF: [`Tubes_EdgeAI_Clothesline_Kelompok1.pdf`](program5_tubes_edge_ai/presentation/Tubes_EdgeAI_Clothesline_Kelompok1.pdf)
  - Diagram Alur (Draw.io & PNG): [`diagram_alur_implementasi.drawio`](program5_tubes_edge_ai/presentation/diagram_alur_implementasi.drawio) · [`diagram_alur_implementasi.png`](program5_tubes_edge_ai/presentation/diagram_alur_implementasi.png)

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
