import cv2
from ultralytics import YOLO

from lane_detection import detect_lanes
from distance_estimator import estimate_distance
from object_counter import ObjectCounter
from traffic_light_detector import detect_traffic_light

# Load YOLO model
model = YOLO("yolov8n.pt")

cap = cv2.VideoCapture(0)

counter = ObjectCounter()

class_names = model.names

while True:

    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    boxes = results[0].boxes.xyxy
    classes = results[0].boxes.cls

    counts = counter.update(classes, class_names)

    for box, cls in zip(boxes, classes):

        x1,y1,x2,y2 = map(int, box)

        label = class_names[int(cls)]

        width = x2 - x1
        distance = estimate_distance(width)

        cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),2)

        text = f"{label} {distance}m"

        cv2.putText(
            frame,
            text,
            (x1,y1-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )

    # Lane detection
    frame = detect_lanes(frame)

    # Traffic light detection
    light = detect_traffic_light(frame)

    if light:
        cv2.putText(
            frame,
            f"Traffic Light: {light}",
            (30,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,0,255),
            3
        )

    # Object counts display
    y_offset = 80
    for obj, count in counts.items():
        cv2.putText(
            frame,
            f"{obj}: {count}",
            (30,y_offset),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255,255,0),
            2
        )
        y_offset += 30

    cv2.imshow("AI Perception System", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()