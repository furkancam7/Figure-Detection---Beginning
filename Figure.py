import cv2 as cv


cap = cv.VideoCapture(0)

# Detect and highlight figures in real-time from webcam feed using a pre-trained Haar Cascade classifier.
def crossing(cap):
    figure_detection = cv.CascadeClassifier("crossing.xml") # Pre-trained Haar Cascade classifier for figure detection
    while True:
        control, frame = cap.read()
        gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
        result = figure_detection.detectMultiScale(gray, 1.1, 4) # Detect figures in the grayscale frame

        for (x, y, w, h) in result: # Draw rectangles around detected figures and label them
            cv.putText(frame, "Figure ", (x, y - 10),
                        cv.FONT_HERSHEY_COMPLEX, 1, (255, 0, 0), 3)
            cv.rectangle(frame, (x, y), (x + w, y + h),
                          (255, 0, 0), 4)

        if cv.waitKey(10) & 0xFF == ord('q'):
            break

        cv.imshow("Figure Detection", frame)


  
while True:
    crossing(cap)

cap.release()
cv.destroyAllWindows()
