import cv2
import os
import threading
import time
from . import config
from .zone_logic import is_inside_zone, get_zone_rect
from .temporal_engine import TemporalEngine
from .tracker import CentroidTracker

class DetectionSystem:
    def __init__(self):
        self.cap = None
        self.is_running = False
        self.lock = threading.Lock()
        self.current_frame = None
        
        self.face_cascade = cv2.CascadeClassifier(config.HAAR_CASCADE_PATH)
        self.temporal_engine = TemporalEngine()
        self.tracker = CentroidTracker(max_disappeared=30)
        
        # Store current metrics to return in get_status
        self.current_metrics = {
            "status": "System Offline",
            "occupancy": 0,
            "total_logged": 0,
            "engagement_score": 0,
            "avg_restlessness": 0.0,
            "zonal_distribution": {"Front": 0, "Middle": 0, "Back": 0}
        }
        
        self.thread = None

    def start(self):
        if self.is_running:
            return True, "already running"
        if self.face_cascade.empty():
            self.current_metrics["status"] = "Face model unavailable"
            return False, "Face detection model is missing or unreadable."

        backends = [cv2.CAP_DSHOW, cv2.CAP_ANY] if os.name == "nt" else [cv2.CAP_V4L2, cv2.CAP_ANY]
        for backend in backends:
            self.cap = cv2.VideoCapture(config.CAMERA_INDEX, backend)
            if self.cap.isOpened():
                break
            self.cap.release()
            self.cap = None

        if self.cap is None or not self.cap.isOpened():
            self.current_metrics["status"] = "Camera unavailable"
            return False, "Camera unavailable. Connect a webcam or pass the camera device into the container."

        self.is_running = True
        self.temporal_engine.reset()
        # Reset tracker
        self.tracker = CentroidTracker(max_disappeared=30)
        
        self.thread = threading.Thread(target=self._loop, daemon=True)
        self.thread.start()
        return True, "started"

    def stop(self):
        self.is_running = False
        if self.thread is not None:
            self.thread.join(timeout=2.0)
            self.thread = None
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        self.temporal_engine.reset()
        self.current_metrics = {
            "status": "System Offline",
            "occupancy": 0,
            "total_logged": 0,
            "engagement_score": 0,
            "avg_restlessness": 0.0,
            "zonal_distribution": {"Front": 0, "Middle": 0, "Back": 0}
        }
        with self.lock:
            self.current_frame = None

    def _loop(self):
        while self.is_running and self.cap.isOpened():
            ret, frame = self.cap.read()
            if not ret:
                time.sleep(0.01)
                continue
                
            frame = cv2.flip(frame, 1) # Mirror effect
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # Detect faces
            faces = self.face_cascade.detectMultiScale(gray, 1.1, 4)
            h, w = frame.shape[:2]
            
            rects = []
            for (fx, fy, fw, fh) in faces:
                rects.append((fx, fy, fw, fh))
                cv2.rectangle(frame, (fx, fy), (fx+fw, fy+fh), (255, 0, 0), 2)
            
            # Update tracker
            tracked_objects = self.tracker.update(rects)
            
            # Draw Zone
            zx1, zy1, zx2, zy2 = get_zone_rect(w, h)
            cv2.rectangle(frame, (zx1, zy1), (zx2, zy2), (0, 255, 255), 2)
            
            # Update temporal logic
            self.temporal_engine.update(tracked_objects, w, h, is_inside_zone)
            
            # Get latest metrics
            raw_faces_count = len(rects)
            tracked_count = len(tracked_objects)
            self.current_metrics = self.temporal_engine.get_metrics(raw_faces_count, tracked_count)
            
            # Draw Tracker IDs
            for object_id, obj_data in tracked_objects.items():
                cx, cy = obj_data["centroid"]
                
                # Check if marked present
                is_present = self.temporal_engine.is_present.get(object_id, False)
                color = (0, 255, 0) if is_present else (0, 0, 255)
                
                # Draw ID text above centroid
                text = f"ID {object_id}"
                cv2.putText(frame, text, (cx - 10, cy - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
                cv2.circle(frame, (cx, cy), 4, color, -1)
            
            # Encode frame
            ret, buffer = cv2.imencode('.jpg', frame)
            if ret:
                with self.lock:
                    self.current_frame = buffer.tobytes()
                    
    def get_frame(self):
        with self.lock:
            if self.current_frame is not None:
                return self.current_frame
        return None

    def get_status(self):
        return {
            "is_running": self.is_running,
            **self.current_metrics
        }

# Singleton instance
detection_system = DetectionSystem()
