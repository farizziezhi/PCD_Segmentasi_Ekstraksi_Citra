# ============================================
# 1. OTSU THRESHOLDING
# ============================================

import cv2
import os
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("hasil_segmentasi", exist_ok=True)

img = cv2.imread('buah.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Histogram
hist, bins = np.histogram(gray.ravel(), 256, [0,256])

# Otsu Thresholding
thresh_val, otsu_biner = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Simpan hasil
cv2.imwrite("hasil_segmentasi/otsu_biner.jpg", otsu_biner)

# Simpan histogram
plt.figure()
plt.plot(hist, color='black')
plt.axvline(thresh_val, color='red', linestyle='--', label=f'Otsu={thresh_val:.0f}')
plt.legend()
plt.title("Histogram + Ambang Otsu")
plt.savefig("hasil_segmentasi/otsu_histogram.jpg", bbox_inches='tight', dpi=200)
plt.close()

print("✅ Otsu Thresholding selesai disimpan!")
