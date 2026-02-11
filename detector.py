import cv2
from ultralytics import YOLO
from collections import defaultdict
import time

model = YOLO("yolov8n.pt")

def detect_objects(callback_save, session_start_time):
    cap = cv2.VideoCapture(0)
    unique_objects = defaultdict(int)
    seen_ids = set()
    last_save = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model.track(frame, persist=True)

        if results and results[0].boxes.id is not None:
            for box, obj_id in zip(results[0].boxes.cls, results[0].boxes.id):
                class_name = model.names[int(box)]
                obj_id = int(obj_id)

                if obj_id not in seen_ids:
                    seen_ids.add(obj_id)
                    unique_objects[class_name] += 1

        # Save every 5 seconds
        if time.time() - last_save > 5:
            callback_save(dict(unique_objects), session_start_time)
            last_save = time.time()

        cv2.imshow("Detection Running...", frame)
        if cv2.waitKey(1) & 0xFF == 27:  # ESC optional
            break

    cap.release()
    cv2.destroyAllWindows()
