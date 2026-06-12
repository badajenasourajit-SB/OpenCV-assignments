import cv2
import mediapipe as mp
import numpy as np

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

canvas = np.zeros((480, 640, 3), dtype=np.uint8)

prev_x = 0
prev_y = 0

while True:
    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    h, w, _ = frame.shape

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:

        for hand_landmarks in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

            index_tip = hand_landmarks.landmark[8]

            x = int(index_tip.x * w)
            y = int(index_tip.y * h)

            cv2.circle(frame, (x, y), 8, (0, 255, 0), -1)

            if prev_x == 0 and prev_y == 0:
                prev_x = x
                prev_y = y

            cv2.line(
                canvas,
                (prev_x, prev_y),
                (x, y),
                (0, 255, 0),
                5
            )

            prev_x = x
            prev_y = y

    else:
        prev_x = 0
        prev_y = 0

    combined = cv2.add(frame, canvas)

    cv2.imshow("Virtual Drawing Board", combined)

    key = cv2.waitKey(1)

    if key == ord('c'):
        canvas[:] = 0

    elif key == ord('s'):
        cv2.imwrite("drawing.png", canvas)
        print("Drawing saved as drawing.png")

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()