import cv2
import numpy as np

def preprocessing_algorithm(image_path):
    
    original_img = cv2.imread(image_path)
    
    gray_img = cv2.cvtColor(original_img, cv2.COLOR_BGR2GRAY)
    
    median_blur_img = cv2.medianBlur(gray_img, 5)
    
    normalized_img = cv2.normalize(
        median_blur_img, 
        None, 
        0, 255, 
        cv2.NORM_MINMAX
    )
    
    return normalized_img
