import cv2
import numpy as np

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()

    if not ret:
        break

    h, w = frame.shape[:2]

    small = cv2.resize(frame, (w//2, h//2))

    top_left = small

    top_right = cv2.flip(small, 0)

    hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
    bottom_left = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

    b, g, r = cv2.split(small)

    zero = np.zeros_like(b)

    red_only = cv2.merge([zero, zero, r])

    top = np.hstack((top_left, top_right))
    bottom = np.hstack((bottom_left, red_only))

    final = np.vstack((top, bottom))

    cv2.imshow("4 Views", final)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()