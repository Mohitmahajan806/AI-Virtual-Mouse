import cv2
import mediapipe as mp
import pyautogui
import math
import time


class AIVirtualMouse:

    def __init__(self):

        # Get computer screen size
        self.screen_w, self.screen_h = pyautogui.size()

        # MediaPipe
        self.mp_hands = mp.solutions.hands
        self.mp_draw = mp.solutions.drawing_utils

        self.hands = self.mp_hands.Hands(
            max_num_hands=1,
            min_detection_confidence=0.7,
            min_tracking_confidence=0.7
        )

        self.prev_x = 0
        self.prev_y = 0
        self.smooth = 5

        # Click delay
        self.last_left_click = 0
        self.last_right_click = 0

        self.click_delay = 0.7


    # Find distance between two points
    def distance(self, p1, p2):

        return math.hypot(
            p1.x - p2.x,
            p1.y - p2.y
        )


    # Move mouse
    def move_mouse(self, index_tip):

        x = int(
            (index_tip.x - 0.10)
            / 0.80
            * self.screen_w
        )

        y = int(
            (index_tip.y - 0.10)
            / 0.80
            * self.screen_h
        )

        # Keep mouse inside screen
        x = max(
            0,
            min(self.screen_w - 1, x)
        )

        y = max(
            0,
            min(self.screen_h - 1, y)
        )

        # Smooth movement
        new_x = self.prev_x + (
            x - self.prev_x
        ) / self.smooth

        new_y = self.prev_y + (
            y - self.prev_y
        ) / self.smooth

        pyautogui.moveTo(
            int(new_x),
            int(new_y)
        )

        self.prev_x = new_x
        self.prev_y = new_y


    # Check gestures
    def check_gestures(
        self,
        thumb,
        index,
        middle
    ):

        # Thumb + Index
        # LEFT CLICK

        if self.distance(
            thumb,
            index
        ) < 0.045:

            if time.time() - self.last_left_click > self.click_delay:

                pyautogui.click()

                self.last_left_click = time.time()

                return "LEFT CLICK"


        # Thumb + Middle
        # RIGHT CLICK

        if self.distance(
            thumb,
            middle
        ) < 0.045:

            if time.time() - self.last_right_click > self.click_delay:

                pyautogui.rightClick()

                self.last_right_click = time.time()

                return "RIGHT CLICK"


        return "MOVE"


    # Process camera frame
    def process_frame(self, frame):

        # Flip camera
        frame = cv2.flip(frame, 1)

        # Convert BGR to RGB
        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        # Detect hand
        result = self.hands.process(rgb)

        action = "NO HAND"

        if result.multi_hand_landmarks:

            hand = result.multi_hand_landmarks[0]

            points = hand.landmark

            # Draw hand
            self.mp_draw.draw_landmarks(
                frame,
                hand,
                self.mp_hands.HAND_CONNECTIONS
            )

            # Hand points
            thumb = points[4]

            index = points[8]

            middle = points[12]

            # Move mouse
            self.move_mouse(index)

            # Check click
            action = self.check_gestures(
                thumb,
                index,
                middle
            )

        return frame, action


    def close(self):

        self.hands.close()