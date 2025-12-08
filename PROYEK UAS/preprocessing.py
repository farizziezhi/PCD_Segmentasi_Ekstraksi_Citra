import cv2
import numpy as np
import matplotlib.pyplot as plt
import os
import glob

def process_image(image_path, output_root_folder):
    filename = os.path.basename(image_path)
    name_without_ext = os.path.splitext(filename)[0]
    
    current_output_folder = os.path.join(output_root_folder, name_without_ext)
    if not os.path.exists(current_output_folder):
        os.makedirs(current_output_folder)
        print(f"Folder '{current_output_folder}' berhasil dibuat.")
    
    print(f"Memproses: {filename} ...")

    original_img = cv2.imread(image_path)
    if original_img is None:
        print(f"Error: Gagal membaca gambar dari '{image_path}'.")
        return

    gray_img = cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY)
    cv2.imwrite(os.path.join(current_output_folder, '1_grayscale.jpg'), gray_img)

    median_blur_img = cv2.medianBlur(gray_img, 5)
    cv2.imwrite(os.path.join(current_output_folder, '2_median_blur.jpg'), median_blur_img)

    normalized_img = cv2.normalize(median_blur_img, None, 0, 255, cv2.NORM_MINMAX)
    normalized_img = cv2.normalize(median_blur_img, None, 0, 255, cv2.NORM_MINMAX)
    cv2.imwrite(os.path.join(current_output_folder, '3_normalized.jpg'), normalized_img)

    original_rgb = cv2.cvtColor(original_img, cv2.COLOR_BGR2RGB)

    plt.figure(figsize=(16, 5)) 

    plt.subplot(1, 4, 1)
    plt.imshow(original_rgb)
    plt.title('[Original]')
    plt.axis('off')

    plt.subplot(1, 4, 2)
    plt.imshow(gray_img, cmap='gray')
    plt.title('[Grayscale]')
    plt.axis('off')

    plt.subplot(1, 4, 3)
    plt.imshow(median_blur_img, cmap='gray')
    plt.title('[Median Blur]')
    plt.axis('off')

    plt.subplot(1, 4, 4)
    plt.imshow(normalized_img, cmap='gray')
    plt.title('[Normalized]')
    plt.axis('off')

    plt.tight_layout()
    
    plot_path = os.path.join(current_output_folder, 'tabel_preprocessing.png')
    plt.savefig(plot_path)
    plt.close() 
    
    print(f"  -> Selesai. Hasil tersimpan di '{current_output_folder}'")

def main():
    input_folder = 'gambar_input'
    output_root_folder = 'hasil_preprocessing'
    
    if not os.path.exists(output_root_folder):
        os.makedirs(output_root_folder)
        print(f"Folder utama '{output_root_folder}' berhasil dibuat.")

    image_pattern = os.path.join(input_folder, '*.jpg')
    image_paths = glob.glob(image_pattern)
    
    if not image_paths:
        print(f"Tidak ditemukan file .jpg di folder '{input_folder}'.")
        return

    print(f"Ditemukan {len(image_paths)} gambar. Memulai pemrosesan batch...")
    
    for img_path in image_paths:
        process_image(img_path, output_root_folder)
        
    print("\n=== Semua proses selesai! ===")

if __name__ == "__main__":
    main()
