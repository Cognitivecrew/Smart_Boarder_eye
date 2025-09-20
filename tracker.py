import cv2
import time
from collections import deque

def bbox_to_centroid(box):
    x1, y1, x2, y2 = box
    return int((x1 + x2) / 2), int((y1 + y2) / 2)

class TrackedObject:
    def __init__(self, tid, bbox, label):
        self.id = tid
        self.box = bbox
        self.label = label
        self.last_seen = time.time()
        self.centroids = deque(maxlen=30)
        self.centroids.append(bbox_to_centroid(bbox))

    def update_from_dnn(self, bbox):
        self.box = bbox
        self.centroids.append(bbox_to_centroid(bbox))
        self.last_seen = time.time()

class SimpleMultiTracker:
    def __init__(self):
        self.objects = {}
        self.next_id = 1

    def update(self, frame, detections, classes=None):
        for det in detections:
            x1, y1, x2, y2, label, conf = det

            if classes and label not in classes:
                continue

            box = [int(x1), int(y1), int(x2), int(y2)]

            matched = None
            for oid, obj in self.objects.items():
                if self._iou(box, obj.box) > 0.4:
                    matched = oid
                    break

            if matched:
                self.objects[matched].update_from_dnn(box)
            else:
                tid = self.next_id
                self.next_id += 1
                self.objects[tid] = TrackedObject(tid, box, label)

    def _iou(self, a, b):
        ax1, ay1, ax2, ay2 = a
        bx1, by1, bx2, by2 = b
        xi1, yi1 = max(ax1, bx1), max(ay1, by1)
        xi2, yi2 = min(ax2, bx2), min(ay2, by2)
        inter = max(0, xi2 - xi1) * max(0, yi2 - yi1)
        A = (ax2 - ax1) * (ay2 - ay1)
        B = (bx2 - bx1) * (by2 - by1)
        return inter / max(A + B - inter, 1)


