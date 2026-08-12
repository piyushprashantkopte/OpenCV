import cv2
# image = cv2.imread('img path', flag)   flag 1:color, 0:gray, -1:unchanged
image = cv2.imread('E:\OpenCV\shirt.png')  #default flag 1

if image is None:
    print('Error img not found')
else:
    print('Image loaded successfully')