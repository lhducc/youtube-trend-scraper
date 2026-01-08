import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

MONGO_USER = os.getenv("MONGO_USER")
MONGO_PASSWORD = os.getenv("MONGO_PASSWORD")
MONGO_HOST = os.getenv("MONGO_HOST", "localhost")
MONGO_PORT = os.getenv("MONGO_PORT", "27017")
MONGO_DB_NAME = os.getenv("MONGO_DB_NAME", "youtube_trends_db")

def get_database():
    mongo_uri = (
        f"mongodb://{MONGO_USER}:{MONGO_PASSWORD}"
        f"@{MONGO_HOST}:{MONGO_PORT}/"
        f"?authSource=admin"
    )

    client = MongoClient(
        mongo_uri,
        serverSelectionTimeoutMS=2000,   
        connectTimeoutMS=2000,          
        socketTimeoutMS=2000             
    )
    db = client[MONGO_DB_NAME]

    return db