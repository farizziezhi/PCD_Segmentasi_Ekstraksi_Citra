# ============================================
# 2. K-MEANS CLUSTERING
# ============================================

import cv2
import numpy as np
from sklearn.cluster import KMeans
import os

os.makedirs("hasil_segmentasi", exist_ok=True)

img = cv2.imread('buah.jpg')
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Flatten piksel
pixels = img_rgb.reshape((-1, 3))

# K-Means
kmeans = KMeans(n_clusters=3, random_state=0).fit(pixels)
seg_kmeans = kmeans.cluster_centers_[kmeans.labels_].reshape(img_rgb.shape).astype(np.uint8)

# Simpan hasil
cv2.imwrite("hasil_segmentasi/kmeans_segmentasi.jpg", cv2.cvtColor(seg_kmeans, cv2.COLOR_RGB2BGR))

print("✅ Segmentasi K-Means selesai disimpan!")
