import cv2
import numpy as np

def edge_detection_algorithm(image_path):
    
    original_img = cv2.imread(image_path)
    gray_img = cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY)
    
    sobelx = cv2.Sobel(gray_img, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray_img, cv2.CV_64F, 0, 1, ksize=3)
    
    sobel_combined = cv2.magnitude(sobelx, sobely)
    sobel_combined = cv2.convertScaleAbs(sobel_combined)
    
    canny_edges = cv2.Canny(gray_img, 100, 200)
    
    kernel_prewitt_x = np.array([[1, 0, -1],
                                 [1, 0, -1],
                                 [1, 0, -1]])
    kernel_prewitt_y = np.array([[1, 1, 1],
                                 [0, 0, 0],
                                 [-1, -1, -1]])
    
    prewittx = cv2.filter2D(gray_img, -1, kernel_prewitt_x)
    prewitty = cv2.filter2D(gray_img, -1, kernel_prewitt_y)
    
    prewitt_combined = cv2.addWeighted(np.abs(prewittx), 0.5, np.abs(prewitty), 0.5, 0)
    
    return sobel_combined, canny_edges, prewitt_combined
