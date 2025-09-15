import cv2 as cv
import os

cap = cv.VideoCapture(0)


i = 0

# Capture 200 frames from the webcam and save them as grayscale images named n0.jpg, n1.jpg, ..., n199.jpg. Negative images. Press 'q' to quit.
while i < 200:
    control, frame = cap.read()
    gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    cv.imshow("Negative", gray)
    cv.imwrite("negative/n" + str(i) + ".jpg", gray)
    cv.waitKey(0)
    i += 1
    if cv.waitKey(10) & 0xFF == ord('q'):
        break


cap.release()
cv.destroyAllWindows()

