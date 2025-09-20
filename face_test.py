# import cv2
# from face_recog import recognize_face
#
# cap = cv2.VideoCapture(0)  # Open webcam
#
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         break
#
#     # Face recognition
#     person = recognize_face(frame)
#     if person:
#         cv2.putText(frame, f"Recognized: {person}", (50, 50),
#                     cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
#
#     cv2.imshow("Face Recognition", frame)
#
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
#
# cap.release()
# cv2.destroyAllWindows()