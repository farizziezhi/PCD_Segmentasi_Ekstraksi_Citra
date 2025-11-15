# 05_bunga_seg_kmeans.py
# Segmentasi warna bunga menggunakan K-Means (4 klaster)

import cv2, os, numpy as np
from sklearn.cluster import KMeans

os.makedirs("hasil_segmentasi/bunga", exist_ok=True)
np.random.seed(0)

img2 = cv2.imread("bunga.jpg")
if img2 is None:
    raise FileNotFoundError("File 'bunga.jpg' tidak ditemukan.")

gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
img_rgb2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)

_, bin2 = cv2.threshold(gray2, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
pixels2 = img_rgb2.reshape((-1, 3))
kmeans2 = KMeans(n_clusters=4, random_state=0).fit(pixels2)
seg_kmeans2 = kmeans2.cluster_centers_[kmeans2.labels_].reshape(img_rgb2.shape).astype(np.uint8)

cv2.imwrite("hasil_segmentasi/bunga/bunga_seg_kmeans.jpg", cv2.cvtColor(seg_kmeans2, cv2.COLOR_RGB2BGR))
print("✅ Disimpan: hasil_segmentasi/bunga/bunga_seg_kmeans.jpg")