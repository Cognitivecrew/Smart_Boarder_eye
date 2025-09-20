import cv2
import config

def main(source):
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print("❌ Could not open camera with source:", source)
        return

    print("✅ Camera opened successfully:", source)

    while True:
        ret, frame = cap.read()
        if not ret:
            print("❌ Failed to grab frame")
            break

        cv2.imshow("Webcam Test", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "_main_":
    main(config.VIDEO_SRC)