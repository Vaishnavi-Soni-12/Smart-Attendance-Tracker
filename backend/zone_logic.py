from . import config

def is_inside_zone(frame_width: int, frame_height: int, face_box: tuple) -> bool:
    """
    Checks if the center of the face bounding box is inside the configured zone.
    face_box: (x, y, w, h)
    """
    x, y, w, h = face_box
    face_center_x = x + w / 2
    face_center_y = y + h / 2

    zone_x1 = frame_width * config.ZONE_X_START
    zone_y1 = frame_height * config.ZONE_Y_START
    zone_x2 = frame_width * config.ZONE_X_END
    zone_y2 = frame_height * config.ZONE_Y_END

    if (zone_x1 <= face_center_x <= zone_x2) and (zone_y1 <= face_center_y <= zone_y2):
        return True
    return False

def get_zone_rect(frame_width: int, frame_height: int) -> tuple:
    """
    Returns the pixel coordinates of the zone (x1, y1, x2, y2)
    """
    return (
        int(frame_width * config.ZONE_X_START),
        int(frame_height * config.ZONE_Y_START),
        int(frame_width * config.ZONE_X_END),
        int(frame_height * config.ZONE_Y_END)
    )
