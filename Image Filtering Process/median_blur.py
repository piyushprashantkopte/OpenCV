# use for cleaning of the image to remove spots and dusts
# blurred = cv2.medianBlur(image, kernel_size)

import cv2

image = cv2.imread(r'E:\OpenCV\Image Filtering Process\median.png')

blurred = cv2.medianBlur(image, 11)

cv2.imshow('Original Image', image)
cv2.imshow('Blurred Image', blurred)
cv2.waitKey(0)
cv2.destroyAllWindows()