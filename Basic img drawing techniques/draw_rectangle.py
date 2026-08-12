# cv2.rectangle(img, pt1, pt2, color, thickness)
# pt1: (x1,y1) top left corner      pt2: (x2,y2)  bottom right corner
# thckness : -1 fill the box

import cv2

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')

if image is None:
    print('Opps! Could not load img')
    
else:
    print('Image loaded successfully!')
    
    pt1 = (50,50)
    pt2 = (250, 200)
    color = (0, 0, 255) # Red
    thickness = 4
    
    cv2.rectangle(image, pt1, pt2, color, thickness)
    
    cv2.imshow('rectangle image', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()