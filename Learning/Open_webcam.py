# pip install cmake 
# pip install face_recognition
# pip install opencv-python
# pip install numpy

import cv2

# By default webcam is 0 it means u can select web cam if u have more than 1
cap=cv2.VideoCapture(0)

# if camera is not opend
if not cap.isOpened():
    print("Failed to open")
    exit()

# 
while True:
    # capture frame-by-frame
    ret,frame=cap.read()  # ret = success/failure, frame = captured image
    if not ret:
        print("Failed to grab frame")
        break

    # Display the resulting frame
    cv2.imshow('webcam',frame)

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF ==ord('q'):
        break

# Release the capture and close window
cap.release()
cv2.destroyAllWindows()