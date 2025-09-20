from ultralytics import YOLO
from config import DETECTION_CONFIDENCE, CLASS_FILTER

class TorchYOLODetector:
    def __init__(self, model_path="models/yolo11n.pt", conf_threshold=DETECTION_CONFIDENCE):
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold

    def detect(self, frame):
        results = self.model(frame, conf=self.conf_threshold)
        detections = []

        for r in results:
            for box in r.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                conf = float(box.conf[0])
                cls = int(box.cls[0])
                label = self.model.names[cls]

                if label in CLASS_FILTER and conf >= self.conf_threshold:
                    detections.append([x1, y1, x2, y2, label, conf])

        return detections


