import random
import cv2
import cvzone
from cvzone.HandTrackingModule import HandDetector
import time

from Features.ardiuno import switch_off, switch_on, light_on, light_off


def start_gesture_detection():
    cap = cv2.VideoCapture(0)
    cap.set(3, 500)
    cap.set(4, 500)

    detector = HandDetector(maxHands=1)

    timer = 0
    stateResult = False
    startGame = False
    scores = [0, 0]  # [AI, Player] niy

    while True:
        success, img = cap.read()

        # imgScaled = cv2.resize(img, (0, 0), None, 0.875, 0.875)
        # imgScaled = imgScaled[:, 80:480]

        # Find Hands
        hands, img = detector.findHands(img)  # with draw

        if hands:
            hand = hands[0]
            fingers = detector.fingersUp(hand)

            if fingers == [0, 0, 0, 0, 0]:
                print("Shutdown")
                light_on()
                switch_on()
            if fingers == [1, 1, 1, 1, 1]:
                print("all on")
                switch_off()
                light_off()
            if fingers == [1, 0, 0, 0, 0]:
                switch_on()
                light_off()
            if fingers == [0, 1, 0, 0, 0]:
                light_on()
                switch_off()
            if fingers == [1, 1, 0, 0, 0]:
                switch_off()
                light_off()
            if cv2.getWindowProperty('BG', cv2.WND_PROP_VISIBLE) < 1:
                break
            # if fingers == [1, 1,
        cv2.imshow("BG", img)
        key = cv2.waitKey(1)
    cap.release()
    cv2.destroyAllWindows()
start_gesture_detection()