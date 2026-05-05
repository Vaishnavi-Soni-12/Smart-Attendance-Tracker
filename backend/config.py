import os

# Base Directories
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_DIR = os.path.join(BASE_DIR, "model")
DB_PATH = os.getenv("ATTENDANCE_DB_PATH", os.path.join(BASE_DIR, "data", "attendance.db"))

# Camera Configuration
CAMERA_INDEX = 0

# Zone Configuration
# (x1, y1, x2, y2) relative to frame size (e.g., 640x480)
# We will define it as percentages (0 to 1) for flexibility
ZONE_X_START = 0.25
ZONE_Y_START = 0.20
ZONE_X_END = 0.75
ZONE_Y_END = 0.80

# Temporal Configuration
PRESENCE_THRESHOLD_SECONDS = 3.0

# Detection Config
HAAR_CASCADE_PATH = os.path.join(MODEL_DIR, "haarcascade_frontalface_default.xml")
