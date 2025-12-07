from datetime import UTC, datetime, timedelta

from bson import ObjectId
from pymongo import MongoClient
from pymongo.errors import ServerSelectionTimeoutError, ConfigurationError

from components.token_utils import hash_token
from utils.load_env import mongodb_collection, mongodb_db, mongodb_uri
from utils.logger_config import logger

# MongoDB Connection with Error Handling
def get_mongo_client():
    """Get MongoDB client with proper error handling."""
    if not mongodb_uri:
        raise ValueError("MONGODB_URI environment variable is not set")

    try:
        client = MongoClient(
            mongodb_uri,
            serverSelectionTimeoutMS=5000,  # 5 second timeout
            connectTimeoutMS=10000,        # 10 second connection timeout
            maxPoolSize=50,                # Max 50 connections
            retryWrites=True
        )

        # Test the connection
        client.admin.command('ping')
        logger.info("MongoDB connection established successfully")
        return client

    except ServerSelectionTimeoutError:
        logger.error("MongoDB connection timeout - check your connection string and network")
        raise
    except ConfigurationError as e:
        logger.error(f"MongoDB configuration error: {e}")
        raise
    except Exception as e:
        logger.error(f"MongoDB connection error: {e}")
        raise

# Initialize MongoDB with proper error handling
try:
    mongo_client = get_mongo_client()
    db = mongo_client[mongodb_db or "empathybot"]
    collection = db[mongodb_collection or "users"]
    reset_tokens = db["reset_tokens"]
    therapy_sessions = db["therapy_sessions"]

    # Create indexes for better performance
    collection.create_index("profile.email", unique=True)
    reset_tokens.create_index("expires_at", expireAfterSeconds=0)
    therapy_sessions.create_index([("user_id", 1), ("created_at", -1)])

except Exception as e:
    logger.error(f"Failed to initialize MongoDB: {e}")
    # Don't raise here to prevent import errors
    mongo_client = None
    db = None
    collection = None
    reset_tokens = None
    therapy_sessions = None

def create_profile(profile: dict, memory: dict = {}):
    """Mongo Util function to create a user profile.

    Args:
        profile: dict - User profile data
        memory: dict - Initial core memory (optional)
    """
    try:
        if not collection:
            raise ValueError("MongoDB not initialized")

        if not profile or "email" not in profile:
            raise ValueError("Profile must contain email")

        response = collection.insert_one(
            {
                "profile": profile,
                "core_memory": memory,
                "created_at": datetime.now(),
                "updated_at": datetime.now()
            }
        )

        logger.info(f"User profile created successfully: {profile['email']}")
        return response.inserted_id

    except Exception as e:
        logger.error(f"Error creating profile for {profile.get('email', 'unknown')}: {e}")
        raise e
    
def check_and_update_core(core_memory: dict, user_id: str):
    """Mongo Util function to check the core_memory and update it."""
    try:
        old_core_memory = collection.find_one(
            {"_id": ObjectId(user_id)},
            {"core_memory": 1, "_id": 0}
        )

        if (
            old_core_memory and
            old_core_memory.get("core_memory") != core_memory
        ):
            collection.update_one(
                {"_id": ObjectId(user_id)},
                {
                    "$set": {
                        "core_memory": core_memory, 
                        "updated_at": datetime.now() 
                    }
                }
            )
        
    except Exception as e:
        raise e
    
def user_onboarding(core_memory: dict, user_id: str):
    """Mongo utils function to onboarding the user by saving core memory in initial."""
    try:
        collection.update_one(
            {"_id": ObjectId(user_id)},
            {
               "$set": {
                    "core_memory": core_memory, 
                    "updated_at": datetime.now() 
                } 
            }
        )
    except Exception as e:
        raise e
    
def fetch_core(user_id: str):
    """Mongo Util function to return core_memory of a user."""
    try:
        core_memory = collection.find_one(
            {"_id": ObjectId(user_id)},
            {"core_memory": 1, "_id": 0}
        )

        return core_memory.get("core_memory", {})
    
    except Exception as e:
        raise e


def get_user_by_id(user_id: str):
    """Mongo Util function to get user by id."""
    try:
        data = collection.find_one(
            {
                "_id": ObjectId(user_id),
            }
        )

        return data if data else None
    except Exception as e:
        raise e
    
def get_user_by_email(email: str):
    """Mongo Util function to get user by id."""
    try:
        data = collection.find_one(
            {
                "profile.email": email,
            }
        )

        return data if data else None
    except Exception as e:
        raise e
    
def delete_user_by_id(user_id:str):
    """Mongo Utils to delete account db."""
    try:
        collection.delete_one(
            {
                "_id": ObjectId(user_id),
            }
        )

        return True
    except Exception as e:
        raise e
    
def update_password(user_id: str, hashed_password: str):
    """MongoDB Utils to update the user password."""
    try:
        if not collection:
            raise ValueError("MongoDB not initialized")

        result = collection.update_one(
            {"_id": ObjectId(user_id)},
            {"$set": {"profile.password": hashed_password}}
        )

        if result.matched_count == 0:
            raise ValueError(f"User with ID {user_id} not found")

        logger.info(f"Password updated successfully for user {user_id}")

    except Exception as e:
        logger.error(f"Error updating password for user {user_id}: {e}")
        raise e
    

# reset tokens utils
def store_reset_token(user_id: str, token: str):
    """Mongo db utils to store reset token."""
    try:
        hashed = hash_token(token)
        db.reset_tokens.insert_one({
            "user_id": user_id,
            "token": hashed,
            "created_at": datetime.now(UTC),
            "expires_at": datetime.now(UTC) + timedelta(minutes=30),
            "used": False
        })
    except Exception as e:
        raise e

def verify_reset_token(token: str):
    """Mongo db utils to verify reset token."""
    try:
        hashed = hash_token(token)
        record = db.reset_tokens.find_one({"token": hashed})
        if not record:
            return None
        if record["used"] or record["expires_at"] < datetime.now(UTC):
            return None
        return record
    except Exception as e:
        raise e

def mark_token_used(token: str):
    """Mongo db utils to mark reset token true."""
    try:
        hashed = hash_token(token)
        db.reset_tokens.update_one({"token": hashed}, {"$set": {"used": True}})
    except Exception as e:
        raise e

# Therapy session utils
def update_therapy_session(user_id: str, session_data: dict):
    """Mongo utils to save therapy session data."""
    try:
        if not user_id or not isinstance(session_data, dict):
            raise ValueError("Invalid user_id or session_data")
            
        therapy_sessions.insert_one({
            "user_id": str(user_id),  # Ensure string type
            "session_data": session_data,
            "created_at": datetime.now(),
            "modality": session_data.get("modality", "unknown"),
            "session_type": session_data.get("session_type", "therapy")
        })
    except Exception as e:
        logger.error(f"Error saving therapy session: {e}", extra={"user_id": user_id})
        raise e

def get_therapy_history(user_id: str, limit: int = 10):
    """Mongo utils to retrieve therapy session history."""
    try:
        sessions = therapy_sessions.find(
            {"user_id": user_id},
            {"session_data": 1, "created_at": 1, "modality": 1, "_id": 0}
        ).sort("created_at", -1).limit(limit)
        
        return list(sessions)
    except Exception as e:
        raise e

def get_therapy_statistics(user_id: str):
    """Mongo utils to get therapy progress statistics."""
    try:
        total_sessions = therapy_sessions.count_documents({"user_id": user_id})
        
        # Get modality distribution
        pipeline = [
            {"$match": {"user_id": user_id}},
            {"$group": {"_id": "$modality", "count": {"$sum": 1}}},
            {"$sort": {"count": -1}}
        ]
        modality_stats = list(therapy_sessions.aggregate(pipeline))
        
        # Get recent session dates
        recent_sessions = therapy_sessions.find(
            {"user_id": user_id},
            {"created_at": 1, "_id": 0}
        ).sort("created_at", -1).limit(5)
        
        return {
            "total_sessions": total_sessions,
            "modality_distribution": modality_stats,
            "recent_sessions": list(recent_sessions)
        }
    except Exception as e:
        raise e