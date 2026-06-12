import cv2
import mediapipe as mp
import math

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands()

led_on = False
pinch_active = False

while True:
    ret, frame = cap.read()

    if not ret:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame,
                       cv2.COLOR_BGR2RGB)

    results = hands.process(rgb)

    if results.multi_hand_landmarks:

        for hand in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

            h, w, _ = frame.shape

            thumb = hand.landmark[4]
            index = hand.landmark[8]

            x1 = int(thumb.x * w)
            y1 = int(thumb.y * h)

            x2 = int(index.x * w)
            y2 = int(index.y * h)

            distance = math.hypot(
                x2 - x1,
                y2 - y1
            )

            cv2.line(frame,
                     (x1, y1),
                     (x2, y2),
                     (255, 0, 0),
                     2)

            if distance < 30 and not pinch_active:
                led_on = not led_on
                pinch_active = True

            if distance > 40:
                pinch_active = False

    if led_on:
        color = (0, 255, 0)
        text = "ON"
    else:
        color = (0, 0, 255)
        text = "OFF"

    cv2.circle(frame,
               (100, 100),
               30,
               color,
               -1)

    cv2.putText(frame,
                text,
                (80, 160),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                color,
                2)

    cv2.imshow("LED Toggle", frame)

    if cv2.waitKey(1) == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()