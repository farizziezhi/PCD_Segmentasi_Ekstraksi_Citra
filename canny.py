# ============================================
# 4. CANNY EDGE DETECTION
# ============================================

import cv2
import os

os.makedirs("hasil_segmentasi", exist_ok=True)

img = cv2.imread('foto_bersama.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Deteksi tepi
edges = cv2.Canny(gray, 100, 200)

# Simpan hasil
cv2.imwrite("hasil_segmentasi/canny_edges.jpg", edges)

print("✅ Deteksi tepi (Canny) selesai disimpan!")
