# 06_fotobersama_seg_gabor.py
# Gabor filter magnitude untuk foto bersama

import cv2, os
import numpy as np
from skimage import filters

os.makedirs("hasil_segmentasi/foto_bersama", exist_ok=True)
img = cv2.imread("foto_bersama.jpg")
if img is None:
    raise FileNotFoundError("File 'foto_bersama.jpg' not found.")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
gabor_real, gabor_imag = filters.gabor(gray, frequency=0.6)
gabor_magnitude = np.sqrt(gabor_real**2 + gabor_imag**2)

cv2.imwrite("hasil_segmentasi/foto_bersama/foto_seg_gabor.jpg", (gabor_magnitude*255).astype(np.uint8))
print("Saved: hasil_segmentasi/foto_bersama/foto_seg_gabor.jpg")
