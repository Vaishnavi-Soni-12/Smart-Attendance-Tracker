import time
from . import database
from . import config

class TemporalEngine:
    def __init__(self):
        # Maps student_id -> time they entered the zone
        self.faces_in_zone_since = {}
        # Maps student_id -> boolean (whether they have been marked present)
        self.is_present = {}
        # Tracks all unique students ever seen during this session
        self.total_logged_set = set()
        
        # State for latest metrics calculation
        self.latest_tracked_objects = {}
        self.latest_zone_ids = set()

    def update(self, tracked_objects, frame_width, frame_height, is_inside_zone_fn):
        current_time = time.time()
        
        self.latest_tracked_objects = tracked_objects
        current_zone_ids = set()
        
        for object_id, obj_data in tracked_objects.items():
            cx, cy = obj_data["centroid"]
            
            # Simple conversion back to a pseudo-box for zone check
            if is_inside_zone_fn(frame_width, frame_height, (cx, cy, 1, 1)):
                current_zone_ids.add(object_id)
                
                if object_id not in self.faces_in_zone_since:
                    self.faces_in_zone_since[object_id] = current_time
                    self.is_present[object_id] = False
                else:
                    elapsed = current_time - self.faces_in_zone_since[object_id]
                    if elapsed >= config.PRESENCE_THRESHOLD_SECONDS and not self.is_present.get(object_id, False):
                        self.is_present[object_id] = True
                        student_name = f"Student-{object_id}"
                        self.total_logged_set.add(student_name)
                        database.log_attendance(student_name, "Entered")
        
        self.latest_zone_ids = current_zone_ids

        # Handle objects that have left the zone
        missing_ids = set(self.faces_in_zone_since.keys()) - current_zone_ids
        for object_id in missing_ids:
            if self.is_present.get(object_id, False):
                student_name = f"Student-{object_id}"
                database.log_attendance(student_name, "Exited")
            
            # Clean up
            if object_id in self.faces_in_zone_since:
                del self.faces_in_zone_since[object_id]
            if object_id in self.is_present:
                del self.is_present[object_id]

    def _get_depth_zone(self, w, h):
        area = w * h
        # Depth heuristic based on face area
        if area > 35000:
            return "Front"
        elif area > 15000:
            return "Middle"
        else:
            return "Back"

    def get_metrics(self, current_raw_faces_count: int, tracked_objects_count: int) -> dict:
        occupancy = sum(1 for present in self.is_present.values() if present)
        
        # Engagement = raw frontal faces / tracked objects
        engagement = 0
        if tracked_objects_count > 0:
            engagement = min(100, int((current_raw_faces_count / tracked_objects_count) * 100))
        
        # Calculate Advanced Zonal Metrics
        zonal_counts = {"Front": 0, "Middle": 0, "Back": 0}
        total_restlessness = 0.0
        
        for obj_id in self.latest_zone_ids:
            obj_data = self.latest_tracked_objects.get(obj_id)
            if obj_data:
                _, _, w, h = obj_data["bbox"]
                zone = self._get_depth_zone(w, h)
                zonal_counts[zone] += 1
                total_restlessness += obj_data["restlessness"]
                
        avg_restlessness = 0.0
        if len(self.latest_zone_ids) > 0:
            avg_restlessness = round(total_restlessness / len(self.latest_zone_ids), 2)
            
        # Optional: We could do engagement per zone if we tracked which raw face belongs to which zone, 
        # but for simplicity, we report zonal distribution and total engagement.
            
        # Overall Status String
        if occupancy > 0:
            status = f"Tracking {occupancy} Present"
        elif tracked_objects_count > 0:
            status = f"Detecting {tracked_objects_count} face(s)..."
        else:
            status = "No Face Detected"
            
        return {
            "status": status,
            "occupancy": occupancy,
            "total_logged": len(self.total_logged_set),
            "engagement_score": engagement,
            "avg_restlessness": avg_restlessness,
            "zonal_distribution": zonal_counts
        }
    
    def reset(self):
        for object_id, present in self.is_present.items():
            if present:
                student_name = f"Student-{object_id}"
                database.log_attendance(student_name, "Exited")
        self.faces_in_zone_since.clear()
        self.is_present.clear()
        self.latest_tracked_objects.clear()
        self.latest_zone_ids.clear()

