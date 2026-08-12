# use to detect, draw borders, separate object and in feature extraction
# edges = cv2.Canny(image, threshold1, threshold2)
# th1: lower boundary to detect weak edges
# th2: upper boundary to detect strong edges
# if simple term why threshold th1 and th2 are used:
# if pixel is bright make it full bright(255)
# if pixel is dark make it full dark (0)

import cv2

# pass the image as gray scale
img = cv2.imread(r"E:\OpenCV\Edge Detection and Thresholding\flower1.png", cv2.IMREAD_GRAYSCALE)

edges = cv2.Canny(img, 50, 150)

cv2.imshow("Original Image", img)
cv2.imshow('Edges', edges)
cv2.waitKey(0)
cv2.destroyAllWindows()