# Program 4 — Tutorial TensorFlow & Keras (`y = sin(x)`)

Notebook Google Colab ini merupakan implementasi ulang yang siap langsung dijalankan dari dokumen tugas perkuliahan **`Tutorial TensorFlow dan Keras (1).docx`** (`BS1TE-48-REG-03 [HUE]`, Telkom University).

> **Catatan untuk pemula:** **TensorFlow & Keras** adalah library Python untuk latihan *neural network* memprediksi gelombang `y = sin(x)` — dipakai **khusus di Program 4** ini saja (terpisah dari ESP32 pada Program 5 yang memakai Decision Tree C++ murni).

## Cara Menjalankan untuk Pemula (Tanpa Ribet)

### Cara 1 — Pakai Google Colab (Paling Gampang, Tidak Perlu Install Apa-Apa)
1. Buka browser (Chrome / Edge) lalu **login akun Google (Gmail)** Anda.
2. Buka alamat: `https://colab.research.google.com/`.
3. Pada kotak pop-up, klik tab **`GitHub`** *(kalau pop-up tertutup, klik menu atas **`File` → `Open notebook` → tab `GitHub`**)*.
4. Tempel link ini lalu tekan **Enter**:
   ```text
   https://github.com/sar1p/AI-TE-103
   ```
5. Klik file **[`tutorial_tensorflow_keras_sine.ipynb`](tutorial_tensorflow_keras_sine.ipynb)** di folder `program4_tensorflow_keras/`.
6. Setelah terbuka, klik menu atas **`Runtime`** → **`Run all`**.
7. Jika muncul peringatan *"Warning: This notebook was not authored by Google"*, klik **`Run anyway`**.
8. **Tunggu ±1–2 menit** sampai muncul **centang hijau** di sebelah kiri tiap kotak kode dan grafik perbandingan model muncul di bagian bawah.

*(Alternatif kalau punya file `.ipynb` di laptop: di Colab klik tab **`Upload`** → pilih file `tutorial_tensorflow_keras_sine.ipynb` → **`Runtime` → `Run all`**.)*

### Cara 2 — Jalankan Lokal di Laptop (Jupyter Notebook)
1. Pastikan **Python 3.12** sudah terpasang (saat install di Windows, pastikan kotak **`Add python.exe to PATH`** dicentang).
2. Buka **PowerShell** (Windows) atau **Terminal** (macOS/Linux) di dalam folder `AI-TE-103`.
3. Jalankan dua perintah ini satu per satu:
   ```bash
   pip install tensorflow numpy matplotlib notebook
   jupyter notebook program4_tensorflow_keras/tutorial_tensorflow_keras_sine.ipynb
   ```
4. Browser akan terbuka otomatis; klik menu **`Cell` / `Run` → `Run All Cells`**.

## Ringkasan Isi Notebook
1. Pembangkitan **1.000 sampel** kurva `y = sin(x)` dengan *Gaussian noise*.
2. Pembagian data **`60% Train / 20% Validation / 20% Test`**.
3. Perbandingan **Model 1 (`16 → 1`)** vs **Model 2 (`16 → 16 → 1`)** menggunakan optimizer `adam`, loss `mse`, dan metrik `mae`.
