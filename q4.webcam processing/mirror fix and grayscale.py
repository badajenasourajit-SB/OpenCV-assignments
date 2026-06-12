import cv2

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    h, w = frame.shape[:2]

    half = cv2.resize(frame, (w//2, h//2))

    gray = cv2.cvtColor(half, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Gray Half Size", gray)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()