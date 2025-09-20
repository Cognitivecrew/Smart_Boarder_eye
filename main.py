import cv2
import time
import argparse
import threading
import config
from detector import TorchYOLODetector
from face_recognition import recognize_face
from tracker import SimpleMultiTracker
from anomaly import AnomalyDetector, run_dashboard

def draw(frame, tracked, alerts):
    for oid, obj in tracked.items():
        x1, y1, x2, y2 = obj.box
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
        cv2.putText(frame, f"ID{oid}-{obj.label}", (x1, y1 - 5),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    y = 20
    for alert in alerts:
        cv2.putText(frame, f"{alert['type']}:{alert.get('label', '')}", (10, y),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
        y += 25
    return frame

def main(source):
    cap = cv2.VideoCapture(source)
    det = TorchYOLODetector(conf_threshold=config.DETECTION_CONFIDENCE)
    tracked_objects = SimpleMultiTracker()
    ano = AnomalyDetector(config.LOITERING_SECONDS,
                          config.ALERT_COOLDOWN,
                          config.ZONE_POLYGON,
                          config.ALERT_WEBHOOK)

    last = 0
    alerts = []

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # Face recognition
            person, face_box = recognize_face(frame)
            face_alerts = []
            if person:
                cv2.putText(frame, f"Recognized: {person}", (50, 50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
                # Prepare face recognition alert
                face_alert = {
                    "type": "face_recognition",
                    "id": 99999,  # or create a better ID if needed
                    "label": person,
                    "box": face_box,
                    "time": time.time()
                }
                face_alerts.append(face_alert)
                ano.send(face_alert, frame)

            now = time.time()
            detections = []

            if now - last > 0.8:
                detections = det.detect(frame)
                last = now

                tracked_objects.update(frame, detections, config.CLASS_FILTER)
                alerts = ano.check(tracked_objects)

            # Combine all alerts
            all_alerts = alerts + face_alerts

            cv2.imshow("Smart Border Eye", draw(frame, tracked_objects.objects, all_alerts))

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("Program interrupted. Exiting...")

    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", default=config.VIDEO_SRC,
                        help="0 for webcam or path to video file")
    args = parser.parse_args()

    threading.Thread(target=run_dashboard, daemon=True).start()
    main(args.source)

