import cv2 as cv
import os

cap = cv.VideoCapture(0)


i = 0

# Capture 50 frames from the webcam and save them as grayscale images named p0.jpg, p1.jpg, ..., p49.jpg. Positive images. Press 'q' to quit.
while i < 50:
    control, frame = cap.read()
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    cv.imshow("Positive", gray)
    cv.imwrite("positive/p" + str(i) + ".jpg", gray)
    cv.waitKey(0)
    i += 1
    if cv.waitKey(10) & 0xFF == ord('q'):
        break


cap.release()
cv.destroyAllWindows()

