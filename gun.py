import numpy as np
import cv2
import imutils
import datetime

gun_cascade = cv2.CascadeClassifier('cascade.xml')
camera = cv2.VideoCapture(0)

Firstframe = None
gun_exixt = False

while True:

    ret, frame = camera.read()
    if not ret:    
        break

    frame = imutils.resize(frame, width=500)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    gun = gun_cascade.detectMultiScale(gray, 1.3, 5, minSize=(100,100))
    
    if len(gun) > 0:
        gun_exixt = True
    else:
        gun_exixt = False

    for (x, y, w, h) in gun:
        frame = cv2.rectangle(frame,(x,y),(x + w, y + h), (255,0,0), 2)

    if Firstframe is None:
        Firstframe = gray
        continue

    cv2.imshow("Security Feed", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('q'):
        break

    if gun_exixt:
        print("gun detected")
    else:
        print("gun didn't detected")

camera.release()
cv2.destroyAllWindows()
