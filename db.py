from pymongo import MongoClient
from config import MONGO_URI, MONGO_DB, MONGO_COLLECTION
import datetime

# Connect to MongoDB
client = MongoClient(MONGO_URI)
db = client[MONGO_DB]
collection = db[MONGO_COLLECTION]

def save_object_record(record: dict):
    """Insert a document into MongoDB with timestamp."""
    record["timestamp"] = datetime.datetime.utcnow()
    collection.insert_one(record)
    print("[DB] Object saved:", record)
