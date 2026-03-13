def estimate_distance(box_width, focal_length=700, real_width=0.5):
    """
    Estimate object distance using simple pinhole camera model
    """

    if box_width == 0:
        return None

    distance = (real_width * focal_length) / box_width
    return round(distance, 2)