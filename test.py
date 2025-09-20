# import cv2
# from ultralytics import YOLO
#
# # Load the model
# model = YOLO("models/yolov5su.pt")
#
# # Open the webcam (0 usually means default webcam)
# cap = cv2.VideoCapture(0)
# if not cap.isOpened():
#     print("Error: Could not open the webcam.")
#     exit()
#
# while True:
#     ret, frame = cap.read()
#     if not ret:
#         print("Error: Frame not read correctly.")
#         break
#
#     # Run detection
#     results = model(frame)
#
#     # Plot results (you might need to adjust depending on version)
#     annotated_frame = results[0].plot()
#
#     # Show
#     cv2.imshow("YOLO Webcam", annotated_frame)
#
#     # Exit on 'q' key
#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break
#
# cap.release()
# cv2.destroyAllWindows()
