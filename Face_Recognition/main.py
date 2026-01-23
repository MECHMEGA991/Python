# pip install cmake 
# pip install face_recognition
# require pip install dlib , numpy , Pillow
# pip install opencv-python
# pip install numpy

import cv2
import face_recognition
import numpy as np
import csv 
from datetime import datetime

# By default use 0 to get primary web cam
video_capture = cv2.VideoCapture(0)

# Load Know faces

my_image = face_recognition.load_image_file("faces/ankush.jpg")
my_encoding= face_recognition.face_encodings(my_image)[0]

modi_image = face_recognition.load_image_file("faces/modi.jpg")
modi_encoding= face_recognition.face_encodings(modi_image)[0]

known_face_encodings=[my_encoding,modi_encoding]
known_face_names=["Ankush" , "Modi"]

# List of expected students
students=known_face_names.copy()

face_locations =[]
face_encodings=[]

# Get the current date and time 

now=datetime.now()
current_date =now.strftime("%Y-%m-%d")

f=open(f"{current_date}.csv","w+",newline="")
lnwriter=csv.writer(f)

while True:

    _,frame = video_capture.read()
    small_frame =cv2.resize(frame,(0,0),fx =0.25,fy=0.25)
    rgb_small_frame=cv2.cvtColor(small_frame,cv2.COLOR_BGR2RGB)

# Recognize face
    face_locations = face_recognition.face_locations(rgb_small_frame)
    face_encodings = face_recognition.face_encodings(rgb_small_frame,face_locations)

    for face_encoding in face_encodings:
        matches = face_recognition.compare_faces(known_face_encodings,face_encoding)

        face_distance = face_recognition.face_distance(known_face_encodings,face_encoding)

        best_match_index =np.argmin(face_distance)

        if(matches[best_match_index]):
            name=known_face_names[best_match_index]

        # Add text if a person is present

        if name in known_face_names:
            font=cv2.FONT_HERSHEY_SIMPLEX
            bottomLeftCornerOfText =(10, 100)
            fontScale =1.5
            fontColor=(255,0,0)
            thickness=3
            linetype =2
            cv2.putText(frame,name + "Present",bottomLeftCornerOfText,font,fontScale,fontColor,thickness,linetype)


        if name in students:
            students.remove(name)
            current_time =now.strftime("%H:%M:%S")
            lnwriter.writerow([name ,current_time])




        

    cv2.imshow("Attendance",frame)
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

