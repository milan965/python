from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")

db = client["fastapinotesdb"]
notes_collection = db["notes"]