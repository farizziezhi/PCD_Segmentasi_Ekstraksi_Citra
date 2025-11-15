# ============================================
#  SEGMENTASI CITRA DIGITAL - 3 GAMBAR
#  Menyimpan semua hasil 6 panel sebagai file terpisah
# ============================================

import cv2
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from skimage import filters, segmentation, color
import os

# --------------------------------------------
# Siapkan folder penyimpanan
# --------------------------------------------
os.makedirs("hasil_segmentasi", exist_ok=True)

def simpan_hasil(nama_file, citra, mode='rgb'):
    """Menyimpan citra ke folder hasil_segmentasi"""
    path = os.path.join("hasil_segmentasi", nama_file)
    if mode == 'rgb':
        cv2.imwrite(path, cv2.cvtColor(citra, cv2.COLOR_RGB2BGR))
    elif mode == 'gray':
        cv2.imwrite(path, citra)
    print(f"💾 Disimpan: {path}")

# ============================================
#  GAMBAR 1 - Buah di Latar Polos
# ============================================

img1 = cv2.imread('buah.jpg')
gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
img_rgb1 = cv2.cvtColor(img1, cv2.COLOR_BGR2RGB)

hist1, bins1 = np.histogram(gray1.ravel(), 256, [0,256])
thresh_val1, otsu_biner = cv2.threshold(gray1, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
otsu_segmentasi = otsu_biner.copy()

pixels1 = img_rgb1.reshape((-1,3))
kmeans1 = KMeans(n_clusters=3, random_state=0).fit(pixels1)
seg_kmeans1 = kmeans1.cluster_centers_[kmeans1.labels_].reshape(img_rgb1.shape).astype(np.uint8)

# Simpan semua 6 panel
simpan_hasil("gambar1_asli.jpg", img_rgb1, mode='rgb')
simpan_hasil("gambar1_grayscale.jpg", gray1, mode='gray')

# Simpan histogram sebagai gambar
plt.figure()
plt.plot(hist1, color='black')
plt.axvline(thresh_val1, color='red', linestyle='--', label=f'Otsu={thresh_val1:.0f}')
plt.legend()
plt.title("Histogram + Ambang Otsu - Gambar 1")
plt.savefig("hasil_segmentasi/gambar1_histogram.jpg", bbox_inches='tight', dpi=200)
plt.close()

simpan_hasil("gambar1_biner_otsu.jpg", otsu_biner, mode='gray')
simpan_hasil("gambar1_seg_otsu.jpg", otsu_segmentasi, mode='gray')
simpan_hasil("gambar1_seg_kmeans.jpg", seg_kmeans1, mode='rgb')


# ============================================
#  GAMBAR 2 - Bunga di Taman
# ============================================

img2 = cv2.imread('bunga.jpg')
gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
img_rgb2 = cv2.cvtColor(img2, cv2.COLOR_BGR2RGB)

_, bin2 = cv2.threshold(gray2, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
pixels2 = img_rgb2.reshape((-1,3))
kmeans2 = KMeans(n_clusters=4, random_state=0).fit(pixels2)
seg_kmeans2 = kmeans2.cluster_centers_[kmeans2.labels_].reshape(img_rgb2.shape).astype(np.uint8)

img2_float = img_rgb2 / 255.0
segments_slic = segmentation.slic(img2_float, n_segments=400, compactness=20, start_label=1)
seg_slic = color.label2rgb(segments_slic, img_rgb2, kind='avg')

hist2, bins2 = np.histogram(gray2.ravel(), 256, [0,256])

# Simpan semua 6 panel
simpan_hasil("gambar2_asli.jpg", img_rgb2, mode='rgb')
simpan_hasil("gambar2_grayscale.jpg", gray2, mode='gray')

plt.figure()
plt.plot(hist2, color='black')
plt.title("Histogram Grayscale - Gambar 2")
plt.savefig("hasil_segmentasi/gambar2_histogram.jpg", bbox_inches='tight', dpi=200)
plt.close()

simpan_hasil("gambar2_biner_otsu.jpg", bin2, mode='gray')
simpan_hasil("gambar2_seg_kmeans.jpg", seg_kmeans2, mode='rgb')
simpan_hasil("gambar2_seg_slic.jpg", seg_slic, mode='rgb')


# ============================================
#  GAMBAR 3 - Foto Bersama / Tekstur
# ============================================

img3 = cv2.imread('foto_bersama.jpg')
gray3 = cv2.cvtColor(img3, cv2.COLOR_BGR2GRAY)
_, bin3 = cv2.threshold(gray3, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
edges = cv2.Canny(gray3, 100, 200)
gabor_real, gabor_imag = filters.gabor(gray3, frequency=0.6)
gabor_magnitude = np.sqrt(gabor_real**2 + gabor_imag**2)

hist3, bins3 = np.histogram(gray3.ravel(), 256, [0,256])

# Simpan semua 6 panel
simpan_hasil("gambar3_asli.jpg", cv2.cvtColor(img3, cv2.COLOR_BGR2RGB), mode='rgb')
simpan_hasil("gambar3_grayscale.jpg", gray3, mode='gray')

plt.figure()
plt.plot(hist3, color='black')
plt.title("Histogram Grayscale - Gambar 3")
plt.savefig("hasil_segmentasi/gambar3_histogram.jpg", bbox_inches='tight', dpi=200)
plt.close()

simpan_hasil("gambar3_biner_otsu.jpg", bin3, mode='gray')
simpan_hasil("gambar3_seg_canny.jpg", edges, mode='gray')
simpan_hasil("gambar3_seg_gabor.jpg", (gabor_magnitude*255).astype(np.uint8), mode='gray')

print("\n✅ Semua 18 citra hasil (6 per gambar) berhasil disimpan di folder 'hasil_segmentasi'!")
