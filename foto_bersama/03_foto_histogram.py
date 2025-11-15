# 03_fotobersama_histogram.py
# Simpan histogram grayscale foto bersama

import cv2, os
import matplotlib.pyplot as plt
import numpy as np

os.makedirs("hasil_segmentasi/foto_bersama", exist_ok=True)
img = cv2.imread("foto_bersama.jpg")
if img is None:
    raise FileNotFoundError("File 'foto_bersama.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
hist, bins = np.histogram(gray.ravel(), 256, [0,256])
plt.figure()
plt.plot(hist, color='black')
plt.title("Histogram Grayscale - Foto Bersama")
plt.savefig("hasil_segmentasi/foto_bersama/foto_histogram.jpg", bbox_inches='tight', dpi=200)
plt.close()
print("Saved: hasil_segmentasi/foto_bersama/foto_histogram.jpg")
