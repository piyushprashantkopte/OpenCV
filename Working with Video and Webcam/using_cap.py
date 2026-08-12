# cv2.videoCapture(source)
# if source=0 laptop/ computer cam
# if source=1 external cam

import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read() # ret = True/False, frame= image
    
    if not ret:
        print('Could not read frame')
        break
    
    cv2.imshow('Webcam feed', frame)
    
    if cv2.waitKey(1) & 0xff == ord('q'):   # 113 = 113
        print('Quitting.....')
        break

cap.release()
cv2.destroyAllWindows()
    