# Video source (0 = webcam, or provide video file path)
VIDEO_SRC = 0

# Confidence threshold for object detection
DETECTION_CONFIDENCE = 0.35

# IOU threshold (used internally by tracker or NMS if needed)
IOU_THRESHOLD = 0.9

# Loitering time (in seconds) to trigger an alert
LOITERING_SECONDS = 3

# Cooldown between alerts for the same object (in seconds)
ALERT_COOLDOWN = 20

# Webhook URL to send alerts to (used by AnomalyDetector)
ALERT_WEBHOOK = "http://127.0.0.1:5000/alert"

# Object classes you care about for detection
CLASS_FILTER = [
    "person", "car", "truck", "bus", "motorbike",
    "dog", "horse", "bottle", "Spectacles", "chair",
    "cell phone", "watch", "phone", "wallet"
]

# Zone polygon for restricted area alerts (in (x, y) format)
ZONE_POLYGON = [(50, 50), (600, 50), (600, 400), (50, 400)]

