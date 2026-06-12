import cv2

cap = cv2.VideoCapture(0)

kernel = 5

while True:
    ret, frame = cap.read()

    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray,
                            (kernel, kernel),
                            0)

    edges = cv2.Canny(blur,
                      50,
                      150)

    cv2.putText(edges,
                f"Kernel: {kernel}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                255,
                2)

    cv2.imshow("Canny Edge", edges)

    key = cv2.waitKey(1)

    if key == ord('w'):
        kernel += 2

    elif key == ord('s'):
        if kernel > 3:
            kernel -= 2

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()