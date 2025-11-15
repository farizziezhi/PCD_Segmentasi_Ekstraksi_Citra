# ============================================
# 6. HISTOGRAM & GRAYSCALE PREPROCESSING
# ============================================

import cv2
import os
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("hasil_segmentasi", exist_ok=True)

img = cv2.imread('bunga.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Simpan grayscale
cv2.imwrite("hasil_segmentasi/grayscale.jpg", gray)

# Simpan histogram
plt.hist(gray.ravel(), 256, [0,256])
plt.title("Histogram Grayscale")
plt.savefig("hasil_segmentasi/histogram_grayscale.jpg", bbox_inches='tight', dpi=200)
plt.close()

print("✅ Histogram dan Grayscale disimpan!")
