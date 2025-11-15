# 05_fotobersama_seg_canny.py
# Canny edge detection untuk foto bersama

import cv2, os
os.makedirs("hasil_segmentasi/foto_bersama", exist_ok=True)
img = cv2.imread("foto_bersama.jpg")
if img is None:
    raise FileNotFoundError("File 'foto_bersama.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
edges = cv2.Canny(gray, 100, 200)
cv2.imwrite("hasil_segmentasi/foto_bersama/foto_seg_canny.jpg", edges)
print("Saved: hasil_segmentasi/foto_bersama/foto_seg_canny.jpg")
