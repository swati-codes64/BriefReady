import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

MONGODB_URI = os.getenv("MONGODB_URI")

if not MONGODB_URI:
    raise ValueError("MONGODB_URI is missing from .env")

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=5000
)

try:
    client.admin.command("ping")
    print("SUCCESS: Connected to MongoDB Atlas!")
except Exception as error:
    print("MongoDB connection failed.")
    print("Error type:", type(error).__name__)
finally:
    client.close()