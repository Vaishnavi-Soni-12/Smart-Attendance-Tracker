from collections import OrderedDict
import math
import numpy as np

class CentroidTracker:
    def __init__(self, max_disappeared=30, max_history=10):
        # Store the next unique object ID available
        self.next_object_id = 0
        
        # OrderedDicts to keep track of objects
        self.objects = OrderedDict()
        self.disappeared = OrderedDict()
        
        # Maximum number of consecutive frames a given object is allowed to be marked as "disappeared"
        self.max_disappeared = max_disappeared
        self.max_history = max_history

    def register(self, centroid, bbox):
        # Register a new object
        self.objects[self.next_object_id] = {
            "centroid": centroid,
            "bbox": bbox,
            "history": [centroid],
            "restlessness": 0.0
        }
        self.disappeared[self.next_object_id] = 0
        self.next_object_id += 1

    def deregister(self, object_id):
        # Deregister an object ID
        del self.objects[object_id]
        del self.disappeared[object_id]

    def _calculate_restlessness(self, history):
        if len(history) < 2:
            return 0.0
        
        # Calculate standard deviation of movement in x and y
        pts = np.array(history)
        # Compute euclidean distance between consecutive frames
        diffs = np.linalg.norm(np.diff(pts, axis=0), axis=1)
        # Average movement per frame
        return float(np.mean(diffs))

    def update(self, rects):
        # If no rects (bounding boxes) are provided, increment disappeared count
        if len(rects) == 0:
            for object_id in list(self.disappeared.keys()):
                self.disappeared[object_id] += 1
                if self.disappeared[object_id] > self.max_disappeared:
                    self.deregister(object_id)
            return self.objects

        # Initialize an array of input centroids for the current frame
        input_centroids = []
        input_bboxes = []
        for (x, y, w, h) in rects:
            cx = x + int(w / 2.0)
            cy = y + int(h / 2.0)
            input_centroids.append((cx, cy))
            input_bboxes.append((x, y, w, h))

        # If currently no objects being tracked, register all input centroids
        if len(self.objects) == 0:
            for i in range(0, len(input_centroids)):
                self.register(input_centroids[i], input_bboxes[i])
        else:
            object_ids = list(self.objects.keys())
            # We need the current centroids to compute distance
            object_centroids = [obj["centroid"] for obj in self.objects.values()]

            # Compute distances between each pair of object centroids and input centroids
            # Using simple greedy matching
            used_rows = set()
            used_cols = set()

            distances = []
            for r, obj_centroid in enumerate(object_centroids):
                for c, inp_centroid in enumerate(input_centroids):
                    d = math.hypot(obj_centroid[0] - inp_centroid[0], obj_centroid[1] - inp_centroid[1])
                    distances.append((d, r, c))
            
            distances.sort(key=lambda x: x[0])

            for d, r, c in distances:
                if r in used_rows or c in used_cols:
                    continue
                
                # Adaptive Thresholding based on existing bounding box size
                # Larger faces (closer) move more pixels, so allow larger distance
                # Smaller faces (farther) should have stricter distance
                obj_data = self.objects[object_ids[r]]
                _, _, bw, bh = obj_data["bbox"]
                area = bw * bh
                
                # Base distance 150. Adjust slightly for very large or very small boxes.
                max_dist = 150
                if area > 40000: # large face
                    max_dist = 250
                elif area < 10000: # small face
                    max_dist = 100

                # If distance is too large, it might be a different person
                if d > max_dist: 
                    continue

                object_id = object_ids[r]
                
                # Update centroid and bbox
                self.objects[object_id]["centroid"] = input_centroids[c]
                self.objects[object_id]["bbox"] = input_bboxes[c]
                
                # Update history
                self.objects[object_id]["history"].append(input_centroids[c])
                if len(self.objects[object_id]["history"]) > self.max_history:
                    self.objects[object_id]["history"].pop(0)
                    
                # Update restlessness
                self.objects[object_id]["restlessness"] = self._calculate_restlessness(self.objects[object_id]["history"])
                
                self.disappeared[object_id] = 0

                used_rows.add(r)
                used_cols.add(c)

            # Handle disappeared objects
            unused_rows = set(range(len(object_centroids))) - used_rows
            for r in unused_rows:
                object_id = object_ids[r]
                self.disappeared[object_id] += 1
                if self.disappeared[object_id] > self.max_disappeared:
                    self.deregister(object_id)

            # Register new objects
            unused_cols = set(range(len(input_centroids))) - used_cols
            for c in unused_cols:
                self.register(input_centroids[c], input_bboxes[c])

        return self.objects
