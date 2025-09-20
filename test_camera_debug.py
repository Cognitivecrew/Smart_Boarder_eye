import cv2
import config

def main(source):
    print(f"🎥 Trying to open video source: {source}")
    cap = cv2.VideoCapture(source)

    if not cap.isOpened():
        print(f"❌ ERROR: Could not open camera/video with source {source}")
        return

    print(f"✅ Successfully opened source {source}")

    frame_count = 0
    while True:
        ret, frame = cap.read()
        frame_count += 1

        if not ret or frame is None:
            print(f"⚠ Frame grab failed at count {frame_count}")
            break

        cv2.imshow("Webcam Debug Test", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            print("🛑 Quit pressed by user")
            break

    cap.release()
    cv2.destroyAllWindows()
    print("🔒 Camera released and windows closed")

if __name__ == "_main_":
    main(config.VIDEO_SRC)