# binary image = black & white image
# contours used to detect skeleton edges in shapes 
# contours, hierarchy = cv2.findContours(image, mode, method)
# image = binary
# mode = retrieval mode     RETR_TREE, RETR_EXTERNAL RETR_LIST etc
# method = detail of contour
# conours = return list of contours
# hierarchy = return relationship between the contours

import cv2

img = cv2.imread("E:\OpenCV\Contours and Shape Detection\shape.png")
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
_, thresh = cv2.threshold(gray, 230, 255, cv2.THRESH_BINARY)

# FIND CONTOURS
contours, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE )


# cv2.drawContours() to see the contours
# cv2.drawContours(image, contours_index, color, thickness)
# contours_index = which shapes to draw: 0: first, 1: second, -1: all(common)

cv2.drawContours(img, contours, -1, (0,255,0), 3)

cv2.imshow("Contours", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
