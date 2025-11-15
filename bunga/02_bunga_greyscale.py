# 02_bunga_grayscale.py
# Simpan grayscale bunga

import cv2, os
os.makedirs("hasil_segmentasi/bunga", exist_ok=True)
img = cv2.imread("bunga.jpg")
if img is None:
    raise FileNotFoundError("File 'bunga.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("hasil_segmentasi/bunga/bunga_grayscale.jpg", gray)
print("Saved: hasil_segmentasi/bunga/bunga_grayscale.jpg")
