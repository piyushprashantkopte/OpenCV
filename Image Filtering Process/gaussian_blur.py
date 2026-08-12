# use for smoothening remove unwanted noise
# blur_image = cv2.GaussianBlur(image, (kernel_size_x, kernel_size_y), sigma)
# kernel size should be odd always eg: (3,3) or (5,5) etc
# As kernel size increse the blur gets increase
# sigma= 0:opencv will decide in its own how much blur should do

import cv2

image = cv2.imread(r'E:\OpenCV\Image Filtering Process\grocery.png')

blurred = cv2.GaussianBlur(image, (7,7), 3) # if 0 opencv will decide

cv2.imshow('Original Image', image)
cv2.imshow('Blurred Image', blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()