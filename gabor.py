# ============================================
# 5. GABOR FILTER
# ============================================

import cv2
import os
import numpy as np
from skimage import filters

os.makedirs("hasil_segmentasi", exist_ok=True)

img = cv2.imread('foto_bersama.jpg')
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Gabor filter
gabor_real, gabor_imag = filters.gabor(gray, frequency=0.6)
gabor_magnitude = np.sqrt(gabor_real**2 + gabor_imag**2)

# Simpan hasil
cv2.imwrite("hasil_segmentasi/gabor_magnitude.jpg", (gabor_magnitude * 255).astype(np.uint8))

print("✅ Ekstraksi tekstur dengan Gabor selesai disimpan!")
