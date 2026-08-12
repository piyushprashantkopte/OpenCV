import cv2
# resize = cv2.resize(src, dsize, fx, fy, interpolation)
# src: img source
# dsize: dimension in tuple -> remember first width than height
# fx, fy: scaling factor (optional)
# interpolation: for pixel quality (optional)

image = cv2.imread('E:\OpenCV\Transformation_Manipulation_Techniques\shirt.png')

if image is None:
    print('Image not found')
else:
    print('Image loaded')
    
    resized = cv2.resize(image, (300, 300))
    
    cv2.imshow('original img', image)
    cv2.imshow('resized img', resized)
    # for resizing first we save img
    cv2.imwrite('resized_output.png', resized)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()