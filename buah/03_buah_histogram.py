# 03_buah_histogram.py
# Simpan histogram grayscale sebagai gambar

import cv2, os
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("hasil_segmentasi/buah", exist_ok=True)
img = cv2.imread("buah.jpg")
if img is None:
    raise FileNotFoundError("File 'buah.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hist, bins = np.histogram(gray.ravel(), 256, [0,256])

plt.figure()
plt.plot(hist, color='black')
plt.title("Histogram Grayscale - Buah")
plt.xlabel("Intensity")
plt.ylabel("Frequency")
plt.savefig("hasil_segmentasi/buah/buah_histogram.jpg", bbox_inches='tight', dpi=200)
plt.close()
print("Saved: hasil_segmentasi/buah/buah_histogram.jpg")
