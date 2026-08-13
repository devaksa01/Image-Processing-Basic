import cv2 as cv

cap = cv.VideoCapture(0)

while cap.isOpened():
    ret, frame = cap.read()
    if ret:
        print(frame)
    if cv.waitKey(1) & 0xFF == ord('q'):
        break