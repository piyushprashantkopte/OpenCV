# cv2.line(img, pt1, pt2, color, thickness)
# pt1: (x1,y1)      pt2: (x2,y2)

import cv2

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')

if image is None:
    print('Opps! Could not load img')
    
else:
    print('Image loaded successfully!')
    
    pt1 = (50,200)
    pt2 = (300, 400)
    color = (255, 0, 0) # Blue
    thickness = 5
    
    cv2.line(image, pt1, pt2, color, thickness)
    
    cv2.imshow('line image', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()