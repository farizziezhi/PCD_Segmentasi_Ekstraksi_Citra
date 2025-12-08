import cv2
import numpy as np

def edge_detection_v2_algorithm(normalized_image_path):
    
    img = cv2.imread(normalized_image_path, cv2.IMREAD_GRAYSCALE)

    sobelx = cv2.Sobel(img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(img, cv2.CV_64F, 0, 1, ksize=3)
    
    sobel_combined = cv2.magnitude(sobelx, sobely)
    sobel_combined = cv2.convertScaleAbs(sobel_combined)
    
    canny_edges = cv2.Canny(img, 100, 200)
    
    kernel_prewitt_x = np.array([[1, 0, -1],
                                 [1, 0, -1],
                                 [1, 0, -1]])
    kernel_prewitt_y = np.array([[1, 1, 1],
                                 [0, 0, 0],
                                 [-1, -1, -1]])

    prewittx = cv2.filter2D(img, -1, kernel_prewitt_x)
    prewitty = cv2.filter2D(img, -1, kernel_prewitt_y)
    
    prewitt_combined = cv2.addWeighted(np.abs(prewittx), 0.5, np.abs(prewitty), 0.5, 0)
    
    return sobel_combined, canny_edges, prewitt_combined
