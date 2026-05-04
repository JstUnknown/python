import cv2
import mediapipe as mp

cap = cv2.VideoCapture(0)

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    min_detection_confidence=0.8,
    min_tracking_confidence=0.5
)

# FUNÇÃO PRA CONTAR DEDOS
def count_fingers(hand_landmarks):
    fingers = []

    tips = [4, 8, 12, 16, 20]

    # POLEGAR (lado)
    if hand_landmarks.landmark[4].x > hand_landmarks.landmark[3].x:
        fingers.append(1)
    else:
        fingers.append(0)

    # OUTROS DEDOS (vertical)
    for tip in tips[1:]:
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[tip - 2].y:
            fingers.append(1)
        else:
            fingers.append(0)

    return sum(fingers)


def drawHandLanMarks(image, hand_landmarks):
    if hand_landmarks:
        for landmarks in hand_landmarks:
            mp_drawing.draw_landmarks(
                image,
                landmarks,
                mp_hands.HAND_CONNECTIONS
            )


while True:
    success, image = cap.read()

    image = cv2.flip(image, 1)

    # IMPORTANTE (MediaPipe precisa RGB)
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hands.process(image_rgb)

    hand_landmarks = results.multi_hand_landmarks

    if hand_landmarks:
        for hand in hand_landmarks:

            # desenha mão
            mp_drawing.draw_landmarks(
                image,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

            # conta dedos
            total = count_fingers(hand)


            cv2.putText(
                image,
                f'Dedos: {total}',
                (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX,
                2,
                (0, 255, 0),
                3
            )

    cv2.imshow("Controlador de Midia", image)

    key = cv2.waitKey(1)
    if key == 32:
        break

cap.release()
cv2.destroyAllWindows()
