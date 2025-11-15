# 04_bunga_biner_otsu.py
# Binerisasi Otsu untuk bunga

import cv2, os
os.makedirs("hasil_segmentasi/bunga", exist_ok=True)
img = cv2.imread("bunga.jpg")
if img is None:
    raise FileNotFoundError("File 'bunga.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, bin_otsu = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
cv2.imwrite("hasil_segmentasi/bunga/bunga_biner_otsu.jpg", bin_otsu)
print("Saved: hasil_segmentasi/bunga/bunga_biner_otsu.jpg")
