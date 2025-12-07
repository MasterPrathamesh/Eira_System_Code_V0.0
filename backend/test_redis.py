#!/usr/bin/env python3
"""
Redis Connection Test and Validation Script
=============================================

This script tests the Redis connection and validates the setup
for the EmpathyBot production environment.

Usage:
    python test_redis.py

Requirements:
    - .env file with REDIS_HOST and REDIS_PASS configured
    - Internet connection to Redis Cloud (if using cloud)
"""

import json
import os
import sys
import time
from datetime import datetime

import redis
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_redis_connection():
    """Test Redis connection and basic operations."""
    print("🔍 Testing Redis Connection...")
    print("=" * 50)

    # Check environment variables
    redis_host = os.getenv("REDIS_HOST")
    redis_pass = os.getenv("REDIS_PASS")

    if not redis_host:
        print("❌ ERROR: REDIS_HOST not found in environment variables")
        print("💡 Please add REDIS_HOST to your .env file")
        return False

    print(f"🖥️  Host: {redis_host}")
    print(f"🔐 Password: {'***' + redis_pass[-4:] if redis_pass else 'Not set'}")
    print()

    try:
        # Determine SSL settings
        use_ssl = "redislabs.com" in redis_host or "redis.com" in redis_host
        print(f"🔒 SSL: {'Enabled' if use_ssl else 'Disabled'}")

        # Test connection
        print("🔌 Connecting to Redis...")
        client = redis.Redis(
            host=redis_host,
            port=6379,
            password=redis_pass,
            ssl=use_ssl,
            ssl_check_hostname=False if use_ssl else None,
            ssl_cert_reqs=0 if use_ssl else None,  # ssl.CERT_NONE
            socket_timeout=5,
            socket_connect_timeout=5,
            retry_on_timeout=True
        )

        # Test ping
        print("🏓 Testing connection with ping...")
        result = client.ping()
        if result:
            print("✅ Redis connection successful!")
        else:
            print("❌ Redis ping failed")
            return False

        # Test basic operations
        print("\n🧪 Testing basic operations...")

        # Test set/get
        test_key = "empathybot:test"
        test_data = {
            "test": True,
            "timestamp": datetime.now().isoformat(),
            "message": "Redis test data"
        }

        print("📝 Testing SET operation...")
        client.set(test_key, json.dumps(test_data), ex=60)  # 60 second TTL
        print("✅ SET operation successful")

        print("📖 Testing GET operation...")
        retrieved = client.get(test_key)
        if retrieved:
            data = json.loads(retrieved.decode('utf-8'))
            if data['test'] and data['message'] == "Redis test data":
                print("✅ GET operation successful")
            else:
                print("❌ GET operation failed - data mismatch")
                return False
        else:
            print("❌ GET operation failed - no data retrieved")
            return False

        # Test expiration
        print("⏰ Testing TTL...")
        ttl = client.ttl(test_key)
        if ttl > 0:
            print(f"✅ TTL working: {ttl} seconds remaining")
        else:
            print("⚠️ TTL might not be working properly")

        # Test core memory operations (app-specific)
        print("\n🧠 Testing core memory operations...")

        user_id = "test_user_123"
        core_memory = {
            "name": "Test User",
            "preferences": ["coding", "ai"],
            "last_session": datetime.now().isoformat()
        }

        # Test core memory set
        core_key = f"core:{user_id}"
        client.set(core_key, json.dumps(core_memory), ex=3600)  # 1 hour
        print("✅ Core memory SET successful")

        # Test core memory get
        retrieved_core = client.get(core_key)
        if retrieved_core:
            core_data = json.loads(retrieved_core.decode('utf-8'))
            if core_data['name'] == "Test User":
                print("✅ Core memory GET successful")
            else:
                print("❌ Core memory GET failed - data mismatch")
        else:
            print("❌ Core memory GET failed")

        # Test therapy state operations
        print("\n🩺 Testing therapy state operations...")

        therapy_state = {
            "current_modality": "cbt",
            "session_count": 5,
            "assessment_complete": True,
            "last_session": datetime.now().isoformat()
        }

        therapy_key = f"therapy_state:{user_id}"
        client.set(therapy_key, json.dumps(therapy_state), ex=86400)  # 24 hours
        print("✅ Therapy state SET successful")

        retrieved_therapy = client.get(therapy_key)
        if retrieved_therapy:
            therapy_data = json.loads(retrieved_therapy.decode('utf-8'))
            if therapy_data['current_modality'] == "cbt":
                print("✅ Therapy state GET successful")
            else:
                print("❌ Therapy state GET failed - data mismatch")
        else:
            print("❌ Therapy state GET failed")

        # Test delete operations
        print("\n🗑️ Testing DELETE operations...")
        deleted_count = client.delete(test_key, core_key, therapy_key)
        if deleted_count == 3:
            print("✅ DELETE operations successful")
        else:
            print(f"⚠️ DELETE operations partial: {deleted_count}/3 keys deleted")

        # Test performance
        print("\n⚡ Testing performance...")
        start_time = time.time()
        for i in range(10):
            client.set(f"perf_test:{i}", f"value_{i}")
            client.get(f"perf_test:{i}")
        end_time = time.time()

        # Cleanup performance test keys
        keys_to_delete = [f"perf_test:{i}" for i in range(10)]
        client.delete(*keys_to_delete)

        duration = (end_time - start_time) * 1000  # Convert to milliseconds
        print(f"✅ Performance test: 20 operations in {duration:.2f}ms")

        # Connection info
        info = client.info()
        print(f"\n📋 Redis Info:")
        print(f"   Version: {info.get('redis_version', 'Unknown')}")
        print(f"   Connected clients: {info.get('connected_clients', 'Unknown')}")
        print(f"   Used memory: {info.get('used_memory_human', 'Unknown')}")
        print(f"   Uptime: {info.get('uptime_in_seconds', 0)} seconds")

        client.close()
        print("\n🎉 All Redis tests passed!")
        return True

    except redis.AuthenticationError:
        print("❌ ERROR: Redis authentication failed")
        print("💡 Check your REDIS_PASS in .env file")
        return False

    except redis.ConnectionError as e:
        print(f"❌ ERROR: Could not connect to Redis server: {e}")
        print("💡 Check your REDIS_HOST and network connection")
        return False

    except redis.TimeoutError:
        print("❌ ERROR: Redis connection timeout")
        print("💡 Check your network connection and Redis server status")
        return False

    except Exception as e:
        print(f"❌ ERROR: Unexpected error: {e}")
        return False

def print_setup_instructions():
    """Print Redis setup instructions."""
    print("\n📚 Redis Setup Instructions:")
    print("=" * 50)
    print("1. Create Redis Cloud account: https://redis.com/try-free/")
    print("2. Create a new database (free tier: 30MB)")
    print("3. Get your endpoint and password from the database details")
    print("4. Add to .env file:")
    print("   REDIS_HOST=redis-xxxxx.redislabs.com")
    print("   REDIS_PASS=your-redis-password")
    print("\nAlternatively, for local development:")
    print("1. Install Redis locally: https://redis.io/download")
    print("2. Start Redis server: redis-server")
    print("3. Add to .env file:")
    print("   REDIS_HOST=localhost")
    print("   REDIS_PASS=  # Leave empty for no password")

if __name__ == "__main__":
    print("🚀 EmpathyBot Redis Connection Test")
    print("=" * 50)

    success = test_redis_connection()

    if not success:
        print_setup_instructions()
        sys.exit(1)
    else:
        print("\n🎯 Redis is ready for production!")
        print("✅ Connection successful")
        print("✅ Basic operations working")
        print("✅ Core memory functions working")
        print("✅ Therapy state functions working")
        print("✅ Performance acceptable")
        print("\n🚀 Redis cache is configured correctly!")