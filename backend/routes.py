from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse
import time
from .detection import detection_system
from . import database

router = APIRouter()

@router.get("/health")
def health():
    return {"status": "ok"}

def generate_frames():
    while True:
        frame = detection_system.get_frame()
        if frame is not None:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')
        else:
            time.sleep(0.1)

@router.get("/video_feed")
def video_feed():
    return StreamingResponse(generate_frames(), media_type="multipart/x-mixed-replace; boundary=frame")

@router.get("/attendance")
def get_attendance():
    return database.get_logs(limit=100)

@router.get("/status")
def get_status():
    return detection_system.get_status()

@router.post("/start")
def start_detection():
    ok, message = detection_system.start()
    if not ok:
        raise HTTPException(status_code=503, detail=message)
    return {"status": "started", "message": message}

@router.post("/stop")
def stop_detection():
    detection_system.stop()
    return {"status": "stopped"}
