import cv2
import mediapipe as mp
from pynput.mouse import Controller, Button

mouse = Controller()

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)

cap = cv2.VideoCapture(0)

cap.set(3, 640)
cap.set(4, 480)

screen_width = 1440
screen_height = 900

dragging = False  # track if mouse is pressed

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)

    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            lm = hand.landmark[8]

            screen_x = int(lm.x * screen_width)
            screen_y = int(lm.y * screen_height)

            mouse.position = (screen_x, screen_y)

            # START DRAG (this is the key 🔥)
            if not dragging:
                mouse.press(Button.left)
                dragging = True

    else:
        # STOP DRAG when no hand detected
        if dragging:
            mouse.release(Button.left)
            dragging = False

    cv2.imshow("Camera", img)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()