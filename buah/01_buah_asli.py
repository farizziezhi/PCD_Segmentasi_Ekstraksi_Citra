# 01_buah_asli.py
# Simpan citra asli buah ke folder hasil_segmentasi/buah/

import cv2, os

os.makedirs("hasil_segmentasi/buah", exist_ok=True)
img = cv2.imread("buah.jpg")
if img is None:
    raise FileNotFoundError("File 'buah.jpg' not found.")
cv2.imwrite("hasil_segmentasi/buah/buah_asli.jpg", img)
print("Saved: hasil_segmentasi/buah/buah_asli.jpg")
