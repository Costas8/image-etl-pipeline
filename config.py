import os

# ======================
# MongoDB Configuration
# ======================
MONGO_URI = "mongodb://localhost:27017/"
MONGO_DB = "image_etl"
MONGO_COLLECTION = "objects"

# ======================
# File Paths
# ======================
BASE_DIR = os.getcwd()
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# ======================
# YOLO Model Configuration
# ======================
YOLO_MODEL = "yolov8n.pt"  # Change to yolov8s.pt or custom model if needed
