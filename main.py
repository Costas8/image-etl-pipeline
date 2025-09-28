import os
import cv2
from detector import Detector
from db import save_object_record
from config import OUTPUT_DIR

# Ensure outputs folder exists
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Initialize YOLO detector
detector = Detector()

# =========================
# Prompt user for folder
# =========================
IMAGE_FOLDER = input("Enter the full path to the folder containing images: ").strip()
if not os.path.isdir(IMAGE_FOLDER):
    print(f"[ERROR] Folder does not exist: {IMAGE_FOLDER}")
    exit(1)

found_images = False

# =========================
# Walk through all images recursively
# =========================
for root, dirs, files in os.walk(IMAGE_FOLDER):
    for file in files:
        if not file.lower().endswith((".jpg", ".png", ".jpeg")):
            continue

        found_images = True
        image_path = os.path.join(root, file)
        print(f"[INFO] Processing {image_path}")

        frame = cv2.imread(image_path)
        if frame is None:
            print(f"[WARN] Could not read image {image_path}")
            continue

        # Full-image ROI
        height, width = frame.shape[:2]
        roi = [(0, 0), (width, 0), (width, height), (0, height)]

        # Detect objects
        objects = detector.detect(frame)

        # Insert detected objects into MongoDB
        for obj in objects:
            record = {
                "image_name": file,
                "label": obj["label"],
                "confidence": obj["confidence"],
                "bbox": obj["bbox"],
                "roi": roi
            }
            save_object_record(record)

        # Draw bounding boxes and labels
        for obj in objects:
            x1, y1, x2, y2 = obj["bbox"]
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(frame, f"{obj['label']} {obj['confidence']:.2f}",
                        (x1, y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Save annotated images
        rel_path = os.path.relpath(root, IMAGE_FOLDER)
        save_path = os.path.join(OUTPUT_DIR, rel_path)
        os.makedirs(save_path, exist_ok=True)
        cv2.imwrite(os.path.join(save_path, file), frame)

if not found_images:
    print(f"[ERROR] No images found in {IMAGE_FOLDER}")
else:
    print(f"[INFO] Processing complete. Annotated images saved to {OUTPUT_DIR}")
