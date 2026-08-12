# cv2.circle(img, center, radius, color, thickness)
# center: (x,y)    thckness : -1 fill the circle

import cv2

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')

if image is None:
    print('Opps! Could not load img')
    
else:
    print('Image loaded successfully!')
    cv2.circle(image, (150,150), 50, (255,0,0), -1)
    
    cv2.imshow('Circle image', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
