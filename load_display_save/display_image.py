import cv2

image = cv2.imread('E:\OpenCV\shirt.png') 

# imshow 
# wait key
# destroy
'''
syntax:
cv2.imshow('Title', image)
cv2.waitKey()               # on click all window will destroy           
cv2.destroyAllWindows()
'''

if image is not None:
    cv2.imshow('Image showing',image) # open the window
    cv2.waitKey(0)      # wait for a key
    cv2.destroyAllWindows()    # close the window
else:
    print('Image could not load')