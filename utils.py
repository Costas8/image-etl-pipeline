import cv2
import numpy as np

def select_polygon(frame, window_name="Draw ROI"):
    """
    Allows user to draw a polygon on the image using mouse clicks.
    Press ENTER when done.
    Returns a list of points [(x1,y1), (x2,y2), ...]
    """
    points = []

    def click(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            points.append((x, y))
            cv2.circle(frame, (x, y), 5, (0, 0, 255), -1)
            cv2.imshow(window_name, frame)

    clone = frame.copy()
    cv2.imshow(window_name, frame)
    cv2.setMouseCallback(window_name, click)
    print("Click to draw polygon points. Press ENTER when done.")
    cv2.waitKey(0)
    cv2.destroyWindow(window_name)
    return points

def point_in_polygon(point, polygon):
    """
    Check if a point (x,y) is inside a polygon (list of points).
    Returns True/False.
    """
    return cv2.pointPolygonTest(np.array(polygon, np.int32), point, False) >= 0
