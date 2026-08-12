# Cropping images using slicing
# syntax: image[startY: endY, startX: endX]
# Y = rows, X = cols

import cv2

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')


if image is not None:
    cropped = image[100:200, 50:150]
    
    cv2.imshow('Original image', image)
    cv2.imshow('Cropped img', cropped)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    