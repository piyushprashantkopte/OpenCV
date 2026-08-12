import cv2

face_cascade = cv2.CascadeClassifier("Face and Object Detection\haarcascade_frontalface_default.xml")

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    
    if not ret or frame is None:
        print("Warning: Empty frame received. Retrying...")
        continue
    
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    faces = face_cascade.detectMultiScale(gray, 1.1, 5)
    """
    detectMultiScale() - scan & detect faces
    1.1 balance, not too slow, blind
    
    minNeighbors = 5    3 -> loose check
                        5 -> safe check
                        6 or more -> strict
    """
    for (x, y,w,h) in faces:
        cv2.rectangle(frame, (x,y), (x+w, y+h), (0,255,0), 2)
    """
    x, y - top left corner
    
    (x+w, y+h) - bottom right
    
    face = [
        (100,150,80,80) face1
        (200,120,90,90) face2
    ]
    x - how far from left
    y - how far from top
    w - width of face
    h - height of face
    """
    
    cv2.imshow("Webcam Face Detection", frame)
    
    if cv2.waitKey(1) & 0xff == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()