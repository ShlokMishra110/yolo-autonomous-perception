import cv2
import numpy as np

def detect_traffic_light(frame):

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    red_lower = np.array([0,120,70])
    red_upper = np.array([10,255,255])

    green_lower = np.array([36,50,70])
    green_upper = np.array([89,255,255])

    yellow_lower = np.array([15,150,150])
    yellow_upper = np.array([35,255,255])

    red_mask = cv2.inRange(hsv, red_lower, red_upper)
    green_mask = cv2.inRange(hsv, green_lower, green_upper)
    yellow_mask = cv2.inRange(hsv, yellow_lower, yellow_upper)

    if red_mask.sum() > 5000:
        return "RED"

    if green_mask.sum() > 5000:
        return "GREEN"

    if yellow_mask.sum() > 5000:
        return "YELLOW"

    return None