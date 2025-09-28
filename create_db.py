from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["image_etl"]          # new database
collection = db["objects"]        # new collection

# Test insert
collection.insert_one({"test": "ok"})
print("Database and collection created!")
