# 06_bunga_seg_slic.py
# Segmentasi bunga menggunakan SLIC superpixels (stabil)

import cv2, os, numpy as np
from skimage import segmentation, color

# --- Buat folder hasil ---
os.makedirs("hasil_segmentasi/bunga", exist_ok=True)

# --- Baca gambar ---
img2 = cv2.imread("bunga.jpg")
if img2 is None:
    raise FileNotFoundError("File 'bunga.jpg' tidak ditemukan.")

# --- Konversi ke RGB dan float (ini yang diubah) ---
img_rgb2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)
# Cukup lakukan pembagian, NumPy akan default ke float32,
# sama seperti perilaku di kode kedua Anda.
img2_float = img_rgb2 / 255.0 

# --- Segmentasi SLIC (sekarang akan menghasilkan output yang sama dengan kode kedua) ---
segments_slic = segmentation.slic(
    img2_float,
    n_segments=400,
    compactness=20,
    start_label=1,
    slic_zero=False
)

# --- Konversi ke warna rata-rata setiap superpixel ---
seg_slic = color.label2rgb(
    segments_slic,
    img_rgb2,
    kind='avg'
)

# --- Simpan hasil SLIC dengan warna benar ---
out_bgr = cv2.cvtColor(seg_slic, cv2.COLOR_RGB2BGR)
# Simpan dengan nama file baru agar tidak menimpa yang lama jika dijalankan lagi
cv2.imwrite("hasil_segmentasi/bunga/bunga_seg_slic.jpg", out_bgr)

print("✅ Disimpan: hasil_segmentasi/bunga/bunga_seg_slic.jpg")