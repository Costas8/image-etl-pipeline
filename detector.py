from ultralytics import YOLO

class Detector:
    """
    YOLO object detector wrapper for detecting objects in images.
    """

    def __init__(self, model_name="yolov8n.pt"):
        # Load YOLOv8 model
        self.model = YOLO(model_name)

    def detect(self, frame):
        """
        Run YOLO detection on a single image frame.

        Parameters:
            frame (np.array): Image array

        Returns:
            List[dict]: Detected objects with label, confidence, and bbox
        """
        results = self.model(frame, verbose=False)[0]
        objects = []
        for box in results.boxes:
            cls = int(box.cls[0])
            label = self.model.names[cls]
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            conf = float(box.conf[0])
            objects.append({
                "label": label,
                "confidence": conf,
                "bbox": (x1, y1, x2, y2)
            })
        return objects
