import os

# MongoDB settings
MONGO_URI = "mongodb://localhost:27017/"
MONGO_DB = "image_etl"
MONGO_COLLECTION = "objects"

# Paths
IMAGE_DIR = os.path.join(os.getcwd(), "images")
OUTPUT_DIR = os.path.join(os.getcwd(), "outputs")

# YOLO model
YOLO_MODEL = "yolov8n.pt"  # You can change to yolov8s.pt or custom model
