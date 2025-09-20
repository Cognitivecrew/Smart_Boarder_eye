from deepface import DeepFace
import cv2


def recognize_face(frame, db_path="faces_db"):
    """
    Detect and recognize faces in a frame using DeepFace.
    Returns (person_name, bounding_box) or (None, None)
    """
    try:
        # DeepFace.find expects image path or numpy array, we use frame as numpy array
        results = DeepFace.find(img_path=frame, db_path=db_path, enforce_detection=False)
        if len(results) > 0 and not results[0].empty:
            identity = results[0].identity[0].split("\\")[-2]  # folder name = person's name

            # You can detect face box using a face detector or approximate here:
            # For simplicity, assume full frame (or integrate face detector separately)
            h, w, _ = frame.shape
            face_box = [0, 0, w, h]  # update with real box if detected

            return identity, face_box
        else:
            return None, None
    except Exception as e:
        print("Recognition error:", e)
        return None, None
