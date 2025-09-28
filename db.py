from pymongo import MongoClient
from config import MONGO_URI, MONGO_DB, MONGO_COLLECTION
import datetime

# Connect to MongoDB
client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
collection = db[MONGO_COLLECTION]

def save_object_record(record: dict):
    """
    Inserts an object detection record into MongoDB with timestamp.
    
    Parameters:
        record (dict): Object data containing image_name, label, confidence, bbox, roi
    """
    record["timestamp"] = datetime.datetime.utcnow()
    collection.insert_one(record)
    print(f"[DB] Object saved: {record}")
