import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import glob

def process_image(image_path, output_root_folder, original_folder_name):
    current_output_folder = os.path.join(output_root_folder, original_folder_name)
    if not os.path.exists(current_output_folder):
        os.makedirs(current_output_folder)
        print(f"Folder '{current_output_folder}' berhasil dibuat.")
        
    print(f"Memproses: {original_folder_name} (Input: {os.path.basename(image_path)}) ...")

    img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        print(f"Error: Gagal membaca gambar dari '{image_path}'.")
        return

    sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
    
    sobel_combined = cv2.magnitude(sobelx, sobely)
    sobel_combined = cv2.convertScaleAbs(sobel_combined)
    
    cv2.imwrite(os.path.join(current_output_folder, 'sobel.jpg'), sobel_combined)

    canny_edges = cv2.Canny(img, 100, 200)
    
    cv2.imwrite(os.path.join(current_output_folder, 'canny.jpg'), canny_edges)

    kernel_prewitt_x = np.array([[1, 0, -1],
                                 [1, 0, -1],
                                 [1, 0, -1]])
    kernel_prewitt_y = np.array([[1, 1, 1],
                                 [0, 0, 0],
                                 [-1, -1, -1]])

    prewittx = cv2.filter2D(img, -1, kernel_prewitt_x)
    prewitty = cv2.filter2D(img, -1, kernel_prewitt_y)
    
    prewitt_combined = cv2.addWeighted(np.abs(prewittx), 0.5, np.abs(prewitty), 0.5, 0)
    cv2.imwrite(os.path.join(current_output_folder, 'prewitt.jpg'), prewitt_combined)

    plt.figure(figsize=(16, 5))

    plt.subplot(1, 4, 1)
    plt.imshow(img, cmap='gray')
    plt.title('[Input Normalized]')
    plt.axis('off')

    plt.subplot(1, 4, 2)
    plt.imshow(sobel_combined, cmap='gray')
    plt.title('[Sobel]')
    plt.axis('off')

    plt.subplot(1, 4, 3)
    plt.imshow(canny_edges, cmap='gray')
    plt.title('[Canny]')
    plt.axis('off')

    plt.subplot(1, 4, 4)
    plt.imshow(prewitt_combined, cmap='gray')
    plt.title('[Prewitt]')
    plt.axis('off')

    plt.tight_layout()
    
    plot_path = os.path.join(current_output_folder, 'perbandingan_edge.png')
    plt.savefig(plot_path)
    plt.close() 

    print(f"  -> Selesai. Hasil tersimpan di '{current_output_folder}'")

def main():
    input_root_folder = 'hasil_preprocessing'
    output_root_folder = 'hasil_edge_detection_v2'
    
    if not os.path.exists(output_root_folder):
        os.makedirs(output_root_folder)
        print(f"Folder utama '{output_root_folder}' berhasil dibuat.")
    
    if not os.path.exists(input_root_folder):
        print(f"Error: Folder input '{input_root_folder}' tidak ditemukan. Jalankan preprocessing.py dulu.")
        return

    subfolders = [f.path for f in os.scandir(input_root_folder) if f.is_dir()]
    
    if not subfolders:
        print(f"Tidak ditemukan subfolder di '{input_root_folder}'.")
        return

    print(f"Ditemukan {len(subfolders)} folder input. Memulai deteksi tepi...")
    
    for folder in subfolders:
        folder_name = os.path.basename(folder)
        target_image_path = os.path.join(folder, '3_normalized.jpg')
        
        if os.path.exists(target_image_path):
            process_image(target_image_path, output_root_folder, folder_name)
        else:
            print(f"Warning: File '3_normalized.jpg' tidak ditemukan di '{folder_name}'. Skip.")
        
    print("\n=== Semua proses selesai! ===")

if __name__ == "__main__":
    main()
