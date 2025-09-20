# import cv2
#
# class LineCrossDetector:
#     def _init_(self, line_points):
#         self.line_points = line_points
#         self.crossed_ids = set()
#
#     def check_crossing(self, tracked_objects):
#         alerts = []
#         (x1, y1), (x2, y2) = self.line_points
#
#         for oid, obj in tracked_objects.items():
#             cx = int((obj.box[0] + obj.box[2]) / 2)
#             cy = int((obj.box[1] + obj.box[3]) / 2)
#
#             # Object center
#             cv2.circle(obj.frame, (cx, cy), 4, (255, 0, 0), -1)
#
#             # Check crossing
#             if y1 - 5 <= cy <= y1 + 5:  # near the line
#                 if oid not in self.crossed_ids:
#                     alerts.append({
#                         "type": "line_cross",
#                         "label": obj.label,
#                         "id": oid
#                     })
#                     self.crossed_ids.add(oid)
#
#         return alerts
#
#     def draw_line(self, frame):
#         cv2.line(frame, self.line_points[0], self.line_points[1], (0, 0, 255), 2)
#         return frame

#-------------------------------------------------------------------------------------------------------------------
#
# import time
# import cv2
#
# class LineCrossDetector:
#     def _init_(self, line_points=((100, 200), (500, 200)), cooldown=10):
#         """
#         :param line_points: ((x1, y1), (x2, y2)) points of the line
#         :param cooldown: minimum seconds before the same object can trigger again
#         """
#         self.line_points = line_points
#         self.cooldown = cooldown
#         self.last_cross = {}  # store last crossing times by object ID
#
#     def _intersects(self, p1, p2, q1, q2):
#         """Check if two line segments (p1→p2 and q1→q2) intersect."""
#         def ccw(a, b, c):
#             return (c[1]-a[1])(b[0]-a[0]) > (b[1]-a[1])(c[0]-a[0])
#         return ccw(p1, q1, q2) != ccw(p2, q1, q2) and ccw(p1, p2, q1) != ccw(p1, p2, q2)
#
#     def check(self, tracked_objects):
#         """
#         :param tracked_objects: dict of object_id → TrackedObject
#         :return: list of crossing alerts
#         """
#         alerts = []
#         (lx1, ly1), (lx2, ly2) = self.line_points
#         linea, lineb = (lx1, ly1), (lx2, ly2)
#
#         for oid, obj in tracked_objects.items():
#             if len(obj.centroids) < 2:
#                 continue
#
#             p1, p2 = obj.centroids[-2], obj.centroids[-1]  # last movement segment
#             if self._intersects(p1, p2, linea, lineb):
#                 now = time.time()
#                 last_time = self.last_cross.get(oid, 0)
#                 if now - last_time > self.cooldown:
#                     alerts.append({
#                         "type": "line_cross",
#                         "id": oid,
#                         "label": obj.label,
#                         "time": now
#                     })
#                     self.last_cross[oid] = now
#
#         return alerts
#
#     def draw(self, frame):
#         """Draw the detection line on the frame."""
#         cv2.line(frame, self.line_points[0], self.line_points[1], (255, 0, 0), 2)
#         return frame

#----------------------------------------------------------
# import time
# import cv2
#
# class LineCrossDetector:
#     def __init__(self, line_points=((100, 200), (500, 200)), cooldown=10):
#         """
#         :param line_points: ((x1, y1), (x2, y2)) points of the line
#         :param cooldown: minimum seconds before the same object can trigger again
#         """
#         self.line_points = line_points
#         self.cooldown = cooldown
#         self.last_cross = {}  # store last crossing times by object ID
#
#     def _intersects(self, p1, p2, q1, q2):
#         """Check if two line segments (p1→p2 and q1→q2) intersect."""
#         def ccw(a, b, c):
#             return (c[1]-a[1]) * (b[0]-a[0]) > (b[1]-a[1]) * (c[0]-a[0])
#         return ccw(p1, q1, q2) != ccw(p2, q1, q2) and ccw(p1, p2, q1) != ccw(p1, p2, q2)
#
#     def check(self, tracked_objects):
#         """
#         :param tracked_objects: dict of object_id → TrackedObject
#         :return: list of crossing alerts
#         """
#         alerts = []
#         (lx1, ly1), (lx2, ly2) = self.line_points
#         linea, lineb = (lx1, ly1), (lx2, ly2)
#
#         for oid, obj in tracked_objects.items():
#             if len(obj.centroids) < 2:
#                 continue
#
#             p1, p2 = obj.centroids[-2], obj.centroids[-1]  # last movement segment
#             if self._intersects(p1, p2, linea, lineb):
#                 now = time.time()
#                 last_time = self.last_cross.get(oid, 0)
#                 if now - last_time > self.cooldown:
#                     alerts.append({
#                         "type": "line_cross",
#                         "id": oid,
#                         "label": obj.label,
#                         "time": now
#                     })
#                     self.last_cross[oid] = now
#
#         return alerts
#
#     def draw(self, frame):
#         """Draw the detection line on the frame."""
#         cv2.line(frame, self.line_points[0], self.line_points[1], (255, 0, 0), 2)
#         return frame



import time
# import cv2
#
# class LineCrossDetector:
#     def _init_(self, line_points=None):
#         """
#         :param line_points: ((x1, y1), (x2, y2)) points of the line
#         :param cooldown: minimum seconds before the same object can trigger again
#         """
#         if line_points is None:
#             line_points = [(100, 100), (500, 100)]
#         self.line_points = line_points
#
#
#     def _orientation(self, a, b, c):
#         """Helper for orientation test"""
#         val = (b[1] - a[1]) * (c[0] - b[0]) - (b[0] - a[0]) * (c[1] - b[1])
#         if val == 0:
#             return 0  # collinear
#         return 1 if val > 0 else 2  # clock or counter-clock wise
#
#     def _intersects(self, p1, p2, q1, q2):
#         """Check if line segments (p1,p2) and (q1,q2) intersect"""
#         o1 = self._orientation(p1, p2, q1)
#         o2 = self._orientation(p1, p2, q2)
#         o3 = self._orientation(q1, q2, p1)
#         o4 = self._orientation(q1, q2, p2)
#
#         return (o1 != o2) and (o3 != o4)
#
#     def check(self, tracked_objects):
#         alerts = []
#         (x1, y1), (x2, y2) = self.line_points
#
#
#         # for oid, obj in tracked_objects.items():
#         #     if len(obj.centroids) < 5:
#         #         continue
#
#         for obj_id, obj in tracked_objects.items():
#             recent = obj["centroids"][-5:]
#             if len(recent) < 2:
#                 continue
#
#             (old_x, old_y) = recent[0]
#             (new_x, new_y) = recent[-1]
#
#             # Example: check if object crossed line (above/below)
#             if (old_y < y1 and new_y >= y1) or (old_y > y1 and new_y <= y1):
#                 alerts.append({
#                     "type": "LINE_CROSS",
#                     "id": obj_id
#                 })
#
#         return alerts
#
#             # check last 4 movements, not just last one
#         #     recent = obj.centroids[-5:]
#         #     for i in range(len(recent)-1):
#         #         p1, p2 = recent[i], recent[i + 1]
#         #         if self._intersects(p1, p2, line_a, line_b):
#         #             now = time.time()
#         #             last_time = self.last_cross.get(oid, 0)
#         #             if now - last_time > self.cooldown:
#         #                 alerts.append({
#         #                     "type": "line_cross",
#         #                     "id": oid,
#         #                     "label": obj.label,
#         #                     "time": now
#         #                 })
#         #                 self.last_cross[oid] = now
#         #             break  # don’t double-count
#         # return alerts
#
#     def draw(self, frame):
#         cv2.line(frame, self.line_points[0], self.line_points[1], (255, 0, 0), 2)
#         return frame
