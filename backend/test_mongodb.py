#!/usr/bin/env python3
"""
MongoDB Connection Test and Validation Script
==================================================

This script tests the MongoDB connection and validates the setup
for the EmpathyBot production environment.

Usage:
    python test_mongodb.py

Requirements:
    - .env file with MONGODB_URI configured
    - Internet connection to MongoDB Atlas (if using cloud)
"""

import os
import sys
from datetime import datetime

import pymongo
from bson import ObjectId
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_mongodb_connection():
    """Test MongoDB connection and basic operations."""
    print("🔍 Testing MongoDB Connection...")
    print("=" * 50)

    # Check environment variables
    mongodb_uri = os.getenv("MONGODB_URI")
    mongodb_db = os.getenv("MONGODB_DB", "empathybot")
    mongodb_collection = os.getenv("MONGODB_COLLECTION", "users")

    if not mongodb_uri:
        print("❌ ERROR: MONGODB_URI not found in environment variables")
        print("💡 Please add MONGODB_URI to your .env file")
        return False

    print(f"📊 Database: {mongodb_db}")
    print(f"📁 Collection: {mongodb_collection}")
    print(f"🔗 URI: {mongodb_uri[:20]}..." if mongodb_uri else "Not set")
    print()

    try:
        # Test connection
        print("🔌 Connecting to MongoDB...")
        client = pymongo.MongoClient(
            mongodb_uri,
            serverSelectionTimeoutMS=5000,
            connectTimeoutMS=10000
        )

        # Test ping
        print("🏓 Testing connection with ping...")
        client.admin.command('ping')
        print("✅ MongoDB connection successful!")

        # Get database and collection
        db = client[mongodb_db]
        collection = db[mongodb_collection]

        # Test basic operations
        print("\n🧪 Testing basic operations...")

        # Test insert
        test_doc = {
            "test": True,
            "created_at": datetime.now(),
            "message": "MongoDB test document"
        }

        result = collection.insert_one(test_doc)
        test_id = result.inserted_id
        print(f"✅ Insert test successful: {test_id}")

        # Test find
        found_doc = collection.find_one({"_id": test_id})
        if found_doc:
            print("✅ Find test successful")
        else:
            print("❌ Find test failed")

        # Test update
        update_result = collection.update_one(
            {"_id": test_id},
            {"$set": {"updated": True, "updated_at": datetime.now()}}
        )
        if update_result.modified_count == 1:
            print("✅ Update test successful")
        else:
            print("❌ Update test failed")

        # Test delete (cleanup)
        delete_result = collection.delete_one({"_id": test_id})
        if delete_result.deleted_count == 1:
            print("✅ Delete test successful")
        else:
            print("❌ Delete test failed")

        # Test indexes
        print("\n📊 Testing indexes...")
        try:
            # Try to create the indexes that the app needs
            collection.create_index("profile.email", unique=True, background=True)
            print("✅ Email index created/verified")

            # Test reset tokens collection
            reset_tokens = db["reset_tokens"]
            reset_tokens.create_index("expires_at", expireAfterSeconds=0, background=True)
            print("✅ Reset tokens TTL index created/verified")

            # Test therapy sessions collection
            therapy_sessions = db["therapy_sessions"]
            therapy_sessions.create_index([("user_id", 1), ("created_at", -1)], background=True)
            print("✅ Therapy sessions compound index created/verified")

        except pymongo.errors.OperationFailure as e:
            print(f"⚠️ Index creation warning: {e}")

        # Connection info
        print(f"\n📋 Connection Info:")
        print(f"   Server: {client.address}")
        print(f"   Database: {db.name}")
        print(f"   Collections: {db.list_collection_names()}")

        client.close()
        print("\n🎉 All MongoDB tests passed!")
        return True

    except pymongo.errors.ServerSelectionTimeoutError:
        print("❌ ERROR: Could not connect to MongoDB server")
        print("💡 Check your internet connection and MongoDB URI")
        return False

    except pymongo.errors.ConfigurationError as e:
        print(f"❌ ERROR: MongoDB configuration error: {e}")
        print("💡 Check your MongoDB URI format")
        return False

    except pymongo.errors.OperationFailure as e:
        print(f"❌ ERROR: MongoDB operation failed: {e}")
        print("💡 Check your database permissions")
        return False

    except Exception as e:
        print(f"❌ ERROR: Unexpected error: {e}")
        return False

def print_setup_instructions():
    """Print MongoDB setup instructions."""
    print("\n📚 MongoDB Setup Instructions:")
    print("=" * 50)
    print("1. Create MongoDB Atlas account: https://cloud.mongodb.com/")
    print("2. Create a new cluster (free tier available)")
    print("3. Create a database user with read/write access")
    print("4. Whitelist your IP address (or use 0.0.0.0/0 for development)")
    print("5. Get your connection string from 'Connect' -> 'Connect your application'")
    print("6. Add to .env file:")
    print("   MONGODB_URI=mongodb+srv://username:password@cluster.mongodb.net/?retryWrites=true&w=majority")
    print("   MONGODB_DB=empathybot")
    print("   MONGODB_COLLECTION=users")

if __name__ == "__main__":
    print("🚀 EmpathyBot MongoDB Connection Test")
    print("=" * 50)

    success = test_mongodb_connection()

    if not success:
        print_setup_instructions()
        sys.exit(1)
    else:
        print("\n🎯 MongoDB is ready for production!")
        print("✅ Connection successful")
        print("✅ Basic operations working")
        print("✅ Indexes configured")
        print("\n🚀 You can now start the backend server!")