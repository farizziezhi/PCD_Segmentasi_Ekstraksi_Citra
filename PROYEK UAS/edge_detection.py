import cv2
import numpy as np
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
    
    cv2.imwrite(os.path.join(current_output_folder, 'grayscale.jpg'), gray_img)

    sobelx = cv2.Sobel(gray_img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray_img, cv2.CV_64F, 0, 1, ksize=3)
    
    sobel_combined = cv2.magnitude(sobelx, sobely)
    sobel_combined = cv2.convertScaleAbs(sobel_combined)
    
    cv2.imwrite(os.path.join(current_output_folder, 'sobel.jpg'), sobel_combined)

    canny_edges = cv2.Canny(gray_img, 100, 200)
    
    cv2.imwrite(os.path.join(current_output_folder, 'canny.jpg'), canny_edges)

    kernel_prewitt_x = np.array([[1, 0, -1],
                                 [1, 0, -1],
                                 [1, 0, -1]])
    kernel_prewitt_y = np.array([[1, 1, 1],
                                 [0, 0, 0],
                                 [-1, -1, -1]])
    prewittx = cv2.filter2D(gray_img, -1, kernel_prewitt_x)
    prewitty = cv2.filter2D(gray_img, -1, kernel_prewitt_y)
    
    prewitt_combined = cv2.addWeighted(np.abs(prewittx), 0.5, np.abs(prewitty), 0.5, 0)

    cv2.imwrite(os.path.join(current_output_folder, 'prewitt.jpg'), prewitt_combined)

    print(f"  -> Selesai. Hasil tersimpan di '{current_output_folder}'")

def main():
    input_folder = 'gambar_input'
    output_root_folder = 'hasil_output'
    
    if not os.path.exists(output_root_folder):
        os.makedirs(output_root_folder)
        print(f"Folder utama '{output_root_folder}' berhasil dibuat.")
    
    image_pattern = os.path.join(input_folder, '*.jpg')
    image_paths = glob.glob(image_pattern)
    
    if not image_paths:
        print(f"Tidak ditemukan file .jpg di folder '{input_folder}'.")
        return

    print(f"Ditemukan {len(image_paths)} gambar. Memulai deteksi tepi batch...")
    
    for img_path in image_paths:
        process_image(img_path, output_root_folder)
        
    print("\n=== Semua proses selesai! ===")

if __name__ == "__main__":
    main()
