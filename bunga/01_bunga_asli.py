# 01_bunga_asli.py
# Simpan citra asli bunga

import cv2, os
os.makedirs("hasil_segmentasi/bunga", exist_ok=True)
img = cv2.imread("bunga.jpg")
if img is None:
    raise FileNotFoundError("File 'bunga.jpg' not found.")
cv2.imwrite("hasil_segmentasi/bunga/bunga_asli.jpg", img)
print("Saved: hasil_segmentasi/bunga/bunga_asli.jpg")
