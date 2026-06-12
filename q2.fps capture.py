import cv2
import time

cap = cv2.VideoCapture(0)

prev_time = 0

while True:
    ret, frame = cap.read()

    if not ret:
        break

    curr_time = time.time()

    fps = 1 / (curr_time - prev_time) if prev_time != 0 else 0

    prev_time = curr_time

    cv2.putText(frame,
                f"FPS: {int(fps)}",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    cv2.imshow("Webcam Feed", frame)

    key = cv2.waitKey(1)

    if key == ord('s'):
        cv2.imwrite("captured_image.jpg", frame)
        print("Image Saved")

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()