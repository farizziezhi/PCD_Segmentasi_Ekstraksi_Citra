# ============================================
# 3. SLIC SUPERPIXELS
# ============================================

import cv2
import os
import numpy as np
from skimage import segmentation, color

os.makedirs("hasil_segmentasi", exist_ok=True)

img = cv2.imread('bunga.jpg')
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
img_float = img_rgb / 255.0

# Segmentasi SLIC
segments = segmentation.slic(img_float, n_segments=400, compactness=20, start_label=1)
seg_slic = color.label2rgb(segments, img_rgb, kind='avg')

# Simpan hasil
cv2.imwrite("hasil_segmentasi/slic_segmentasi.jpg", cv2.cvtColor((seg_slic * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))

print("✅ Segmentasi SLIC selesai disimpan!")
