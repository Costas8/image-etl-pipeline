from ultralytics import YOLO

class Detector:
    def __init__(self, model_name="yolov8n.pt"):
        self.model = YOLO(model_name)

    def detect(self, frame):
        """
        Run YOLOv8 object detection on a frame.
        Returns list of dicts: [{"label": str, "confidence": float, "bbox": (x1,y1,x2,y2)}, ...]
        """
        results = self.model(frame, verbose=False)[0]
        objects = []
        for box in results.boxes:
            cls = int(box.cls[0])
            label = self.model.names[cls]
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            conf = float(box.conf[0])
            objects.append({"label": label, "confidence": conf, "bbox": (x1, y1, x2, y2)})
        return objects
