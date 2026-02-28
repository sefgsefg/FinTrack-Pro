from motor.motor_asyncio import AsyncIOMotorClient
from core.config import settings
import logging

class Database:
    client: AsyncIOMotorClient = None

db = Database()

async def connect_to_mongo():
    logging.info("Connecting to MongoDB...")
    db.client = AsyncIOMotorClient(settings.MONGODB_URL)
    logging.info("Connected to MongoDB!")

async def close_mongo_connection():
    logging.info("Closing MongoDB connection...")
    if db.client:
        db.client.close()
        logging.info("MongoDB connection closed!")

def get_database():
    return db.client[settings.DATABASE_NAME]

def get_collection(collection_name: str):
    return get_database()[collection_name]
