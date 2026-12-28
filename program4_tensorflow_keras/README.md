# Program 4 — Tutorial TensorFlow & Keras (`y = sin(x)`)

Notebook Google Colab ini merupakan implementasi ulang runnable dari dokumen tugas perkuliahan **`Tutorial TensorFlow dan Keras (1).docx`** (`BS1TE-48-REG-03 [HUE]`, Telkom University).

## Cara Menjalankan
- **Google Colab:** Buka `tutorial_tensorflow_keras_sine.ipynb` di Colab lalu klik **Runtime → Run all**.
- **Lokal:**
  ```bash
  pip install tensorflow numpy matplotlib notebook
  jupyter notebook tutorial_tensorflow_keras_sine.ipynb
  ```

## Ringkasan Isi
1. Pembangkitan 1.000 sampel kurva `y = sin(x)` dengan *Gaussian noise*.
2. Pembagian data `60% Train / 20% Validation / 20% Test`.
3. Perbandingan **Model 1 (`16 → 1`)** vs **Model 2 (`16 → 16 → 1`)** menggunakan optimizer `adam`, loss `mse`, dan metrik `mae`.
