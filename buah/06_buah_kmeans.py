# 06_buah_seg_kmeans.py
# Segmentasi warna menggunakan K-Means (3 klaster) dan simpan

import cv2, os
import numpy as np
from sklearn.cluster import KMeans

os.makedirs("hasil_segmentasi/buah", exist_ok=True)
img = cv2.imread("buah.jpg")
if img is None:
    raise FileNotFoundError("File 'buah.jpg' not found.")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
pixels = img_rgb.reshape((-1,3)).astype(np.float32)

kmeans = KMeans(n_clusters=3, random_state=0).fit(pixels)
seg = kmeans.cluster_centers_[kmeans.labels_].reshape(img_rgb.shape).astype(np.uint8)
# convert back to BGR for cv2.imwrite
cv2.imwrite("hasil_segmentasi/buah/buah_seg_kmeans.jpg", cv2.cvtColor(seg, cv2.COLOR_RGB2BGR))
print("Saved: hasil_segmentasi/buah/buah_seg_kmeans.jpg")
