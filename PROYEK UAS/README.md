# Proyek UAS Pengolahan Citra Digital - Deteksi Tepi (Edge Detection)

Proyek ini berisi implementasi algoritma preprocessing dan deteksi tepi (edge detection) pada citra digital menggunakan Python.

## Struktur File

- `preprocessing.py`: Script untuk melakukan preprocessing pada citra input (grayscale, noise reduction).
- `edge_detection.py`: Versi awal deteksi tepi.
- `edge_detection_v2.py`: Versi pengembangan deteksi tepi dengan visualisasi perbandingan metode (Sobel, Prewitt, Canny).
- `requirements.txt`: Daftar pustaka Python yang dibutuhkan.

## Instalasi

Pastikan Anda telah menginstal Python di komputer Anda.

1. **Persiapkan Environment (Opsional tapi disarankan)**
   Disarankan untuk menggunakan virtual environment agar dependencies tidak tercampur.

   ```bash
   python -m venv venv
   # Aktifkan venv:
   # Windows:
   venv\Scripts\activate
   # macOS/Linux:
   source venv/bin/activate
   ```

2. **Instal Dependencies**
   Jalankan perintah berikut untuk menginstal semua pustaka yang dibutuhkan:

   ```bash
   pip install -r requirements.txt
   ```

   Jika Anda ingin menginstal secara manual tanpa `requirements.txt`:

   ```bash
   pip install opencv-python numpy matplotlib
   ```

## Cara Penggunaan

1. **Jalankan Preprocessing** (jika diperlukan):

   ```bash
   python preprocessing.py
   ```

   Script ini akan memproses gambar dari folder `gambar_input` dan menyimpannya ke `hasil_preprocessing`.

2. **Jalankan Deteksi Tepi**:
   Gunakan script versi 2 untuk hasil yang lebih lengkap dengan visualisasi:
   ```bash
   python edge_detection_v2.py
   ```
   Output akan disimpan di folder `hasil_edge_detection_v2`.

## Dependencies

- OpenCV (`opencv-python`): Untuk pemrosesan citra.
- NumPy (`numpy`): Untuk operasi matriks dan array.
- Matplotlib (`matplotlib`): Untuk visualisasi hasil (plot gambar).
