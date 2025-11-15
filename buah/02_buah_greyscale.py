# 02_buah_grayscale.py
# Konversi ke grayscale dan simpan

import cv2, os

os.makedirs("hasil_segmentasi/buah", exist_ok=True)
img = cv2.imread("buah.jpg")
if img is None:
    raise FileNotFoundError("File 'buah.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("hasil_segmentasi/buah/buah_grayscale.jpg", gray)
print("Saved: hasil_segmentasi/buah/buah_grayscale.jpg")
