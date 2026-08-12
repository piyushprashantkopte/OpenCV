# if pixel is bright make it full bright(255)
# if pixel is dark make it full dark (0)
# thresh_image = cv2.threshold(image, thresh_value, max_value, method)
# image: gray image
# thresh_value: (0-255),  max_value: (255)
# method: commonly used THRESH BINARY

import cv2

img = cv2.imread("E:\OpenCV\Edge Detection and Thresholding\model.png", cv2.IMREAD_GRAYSCALE)

ret, thresh_img = cv2.threshold(img, 120, 255, cv2.THRESH_BINARY)

cv2.imshow('Original Image', img)
cv2.imshow('Thresholded Image', thresh_img)
cv2.waitKey(0)
cv2.destroyAllWindows()

"""
90 - 0 black
130 - 255white
180 - 255 white
50 - 0 black

100,120,150
"""