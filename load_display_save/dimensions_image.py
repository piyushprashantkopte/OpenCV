import cv2

image = cv2.imread('E:\OpenCV\shirt.png') 

if image is not None:
    h, w, c = image.shape
    print(f'image loaded:\nHeight: {h}\nWidth: {w}\nChannel: {c}')
    # if c is none then its gray sacle
else:
    print('Could not load image')