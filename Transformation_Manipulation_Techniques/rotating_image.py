# M = cv2.getRotationMatrix2D(center, angle, scale)
# center = (width//2, height//2)
# rotated_image = cv2.warpAffine(image, M, (width,height))

import cv2

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')

if image is None:
    print('Could not load img')
    
else:
    (h, w) = image.shape[:2]
    
    center = (w//2, h//2)
    M = cv2.getRotationMatrix2D(center, 90, 1.0)
    rotated = cv2.warpAffine(image, M, (w, h))
    
    cv2.imshow('Original image', image)
    cv2.imshow('rotated 90 degree img', rotated)
        
    cv2.waitKey(0)
    cv2.destroyAllWindows()
        

