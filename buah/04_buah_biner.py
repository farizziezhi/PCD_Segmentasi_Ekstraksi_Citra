# 04_buah_biner_otsu.py
# Binerisasi menggunakan Otsu dan simpan

import cv2, os

os.makedirs("hasil_segmentasi/buah", exist_ok=True)
img = cv2.imread("buah.jpg")
if img is None:
    raise FileNotFoundError("File 'buah.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
cv2.imwrite("hasil_segmentasi/buah/buah_biner_otsu.jpg", otsu)
print("Saved: hasil_segmentasi/buah/buah_biner_otsu.jpg")
