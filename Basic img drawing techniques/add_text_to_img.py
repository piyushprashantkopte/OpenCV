# cv2.pullText(img, text, org, font, fontscale, color, thickness)
# org =(x,y)    fontscale: 1.0 normal, 2.0: big


import cv2

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')

if image is None:
    print('Opps! Could not load img')
    
else:
    print('Image loaded successfully!')
    
    cv2.putText(image, 'This is online shopping product', (100,400),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (255,0,0), 2)
    
    cv2.imshow('Adding text over img', image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()