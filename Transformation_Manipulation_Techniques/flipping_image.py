# flipping
# cv2.flip(image, flipcode)
# flipcode: 0: vertical flip, 1: horizontal flip, -1: both vertical and horizontal

import cv2

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')

if image is None:
    print('Could not load img')
    
else:
    flipped_horizontal = cv2.flip(image,1)
    flipped_vertical = cv2.flip(image,0)
    flipped_both = cv2.flip(image,-1)
    
    cv2.imshow('Originl', image)
    cv2.imshow('flipped hhorizontal', flipped_horizontal)
    cv2.imshow('flipped vertical', flipped_vertical)
    cv2.imshow('flipped both', flipped_both)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
