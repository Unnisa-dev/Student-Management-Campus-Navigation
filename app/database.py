from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI")

client = MongoClient(
    MONGO_URI,
    serverSelectionTimeoutMS=5000
)


db = client["student_campus_db"]

student_collection = db["students"]

#campus places collection
campus_places_collection = db["campus_places"]

#history collection
navigation_history_collection = db["navigation_history"]

#Added a counter collection to maintain student_id count
counters_collection = db["counters"]

users_collection = db["users"]

