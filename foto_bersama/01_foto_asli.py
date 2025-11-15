# 01_fotobersama_asli.py
# Simpan citra asli foto bersama

import cv2, os
os.makedirs("hasil_segmentasi/foto_bersama", exist_ok=True)
img = cv2.imread("foto_bersama.jpg")
if img is None:
    raise FileNotFoundError("File 'foto_bersama.jpg' not found.")
cv2.imwrite("hasil_segmentasi/foto_bersama/foto_asli.jpg", img)
print("Saved: hasil_segmentasi/foto_bersama/foto_asli.jpg")
