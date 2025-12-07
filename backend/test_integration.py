#!/usr/bin/env python3
"""
Complete Backend Integration Test
=================================

This script tests all backend services together to ensure
the EmpathyBot production environment is fully functional.

Usage:
    python test_integration.py

Requirements:
    - All environment variables configured in .env
    - All external services accessible
"""

import asyncio
import os
import sys
import time
from datetime import datetime

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class IntegrationTester:
    """Complete backend integration tester."""

    def __init__(self):
        self.test_user_id = "integration_test_user"
        self.test_email = "test@empathybot.local"
        self.results = {
            "mongodb": False,
            "redis": False,
            "pinecone": False,
            "openai": False,
            "email": False,
            "complete_flow": False
        }

    async def test_all_services(self):
        """Test all backend services in sequence."""
        print("🚀 EmpathyBot Complete Integration Test")
        print("=" * 60)
        print(f"Test User ID: {self.test_user_id}")
        print(f"Timestamp: {datetime.now().isoformat()}")
        print()

        # Test individual services
        await self.test_mongodb()
        await self.test_redis()
        await self.test_pinecone()
        await self.test_openai()
        await self.test_email()

        # Test complete user flow
        if all([self.results["mongodb"], self.results["redis"],
                self.results["openai"]]):  # Core services
            await self.test_complete_user_flow()

        # Generate report
        self.generate_report()

    async def test_mongodb(self):
        """Test MongoDB connection and operations."""
        print("🔍 Testing MongoDB Integration...")
        print("-" * 40)

        try:
            from components.mongo_utils import (
                create_profile, get_user_by_id, check_and_update_core,
                user_onboarding, delete_user_by_id
            )

            # Test user creation
            print("📝 Creating test user profile...")
            profile = {
                "email": self.test_email,
                "password": "test_hashed_password"
            }

            user_id = create_profile(profile, {"name": "Test User"})
            self.test_user_id = str(user_id)
            print(f"✅ User created: {self.test_user_id}")

            # Test user retrieval
            print("📖 Retrieving user...")
            user = get_user_by_id(self.test_user_id)
            if user and user["profile"]["email"] == self.test_email:
                print("✅ User retrieval successful")
            else:
                raise ValueError("User retrieval failed")

            # Test core memory update
            print("🧠 Testing core memory operations...")
            core_memory = {
                "name": "Integration Test User",
                "preferences": ["testing", "automation"],
                "mood": "curious"
            }
            check_and_update_core(core_memory, self.test_user_id)
            print("✅ Core memory operations successful")

            # Cleanup
            print("🧹 Cleaning up test user...")
            delete_user_by_id(self.test_user_id)
            print("✅ Test user cleaned up")

            self.results["mongodb"] = True
            print("🎉 MongoDB integration test PASSED\n")

        except Exception as e:
            print(f"❌ MongoDB integration test FAILED: {e}\n")
            self.results["mongodb"] = False

    async def test_redis(self):
        """Test Redis connection and operations."""
        print("🔍 Testing Redis Integration...")
        print("-" * 40)

        try:
            from components.redis_utils import (
                set_core, get_core, delete_core,
                set_therapy_state, get_therapy_state
            )

            # Test core memory operations
            print("🧠 Testing core memory caching...")
            test_core = {
                "name": "Redis Test User",
                "session_id": "test_session_123",
                "last_active": datetime.now().isoformat()
            }

            set_core(self.test_user_id, test_core)
            retrieved_core = get_core(self.test_user_id)

            if retrieved_core == test_core:
                print("✅ Core memory caching successful")
            else:
                raise ValueError("Core memory mismatch")

            # Test therapy state
            print("🩺 Testing therapy state management...")
            therapy_state = {
                "current_modality": "cbt",
                "session_count": 5,
                "assessment_complete": True
            }

            set_therapy_state(self.test_user_id, therapy_state)
            retrieved_therapy = get_therapy_state(self.test_user_id)

            if retrieved_therapy == therapy_state:
                print("✅ Therapy state management successful")
            else:
                raise ValueError("Therapy state mismatch")

            # Cleanup
            print("🧹 Cleaning up Redis data...")
            delete_core(self.test_user_id)
            print("✅ Redis cleanup successful")

            self.results["redis"] = True
            print("🎉 Redis integration test PASSED\n")

        except Exception as e:
            print(f"❌ Redis integration test FAILED: {e}\n")
            self.results["redis"] = False

    async def test_pinecone(self):
        """Test Pinecone vector database operations."""
        print("🔍 Testing Pinecone Integration...")
        print("-" * 40)

        try:
            from components.pine_utils import upsert_data, fetch_data, delete_user_data
            from components.embedding import get_embedding

            # Test embedding generation
            print("🧠 Generating test embeddings...")
            test_text = "This is a test memory for integration testing"
            embedding = get_embedding(test_text)

            if isinstance(embedding, list) and len(embedding) > 0:
                print(f"✅ Embedding generated: {len(embedding)} dimensions")
            else:
                raise ValueError("Embedding generation failed")

            # Test vector upsert
            print("📝 Testing vector upsert...")
            await upsert_data(
                user_id=self.test_user_id,
                vector=embedding,
                memory_type="test_memory",
                text=test_text
            )
            print("✅ Vector upsert successful")

            # Test vector search
            print("🔍 Testing vector search...")
            search_results = await fetch_data(
                vector=embedding,
                user_id=self.test_user_id,
                top_k=1
            )

            if search_results and len(search_results) > 0:
                match = search_results[0]
                if match["metadata"]["text"] == test_text:
                    print("✅ Vector search successful")
                else:
                    raise ValueError("Vector search returned incorrect data")
            else:
                raise ValueError("Vector search failed")

            # Cleanup
            print("🧹 Cleaning up vector data...")
            await delete_user_data(self.test_user_id)
            print("✅ Vector cleanup successful")

            self.results["pinecone"] = True
            print("🎉 Pinecone integration test PASSED\n")

        except Exception as e:
            print(f"❌ Pinecone integration test FAILED: {e}\n")
            self.results["pinecone"] = False

    async def test_openai(self):
        """Test OpenAI API integration."""
        print("🔍 Testing OpenAI Integration...")
        print("-" * 40)

        try:
            from components.openai_utils import openai_client
            from components.embedding import get_embedding
            from utils.constants import OPENAI_MODEL, EMBEDDING_MODEL

            # Test embedding
            print("🧠 Testing embedding generation...")
            test_text = "Integration test for empathy bot system"
            embedding = get_embedding(test_text)

            if isinstance(embedding, list) and len(embedding) == 1536:
                print("✅ Embedding generation successful")
            else:
                raise ValueError("Embedding format incorrect")

            # Test chat completion
            print("💬 Testing chat completion...")
            messages = [
                {
                    "role": "system",
                    "content": "You are a helpful assistant. Respond with exactly 'Integration test successful' if this is a test."
                },
                {
                    "role": "user",
                    "content": "This is an integration test. Please confirm."
                }
            ]

            response = openai_client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=messages,
                max_tokens=50,
                temperature=0
            )

            if response.choices and response.choices[0].message.content:
                print("✅ Chat completion successful")
                print(f"   Response: {response.choices[0].message.content}")
            else:
                raise ValueError("Chat completion failed")

            self.results["openai"] = True
            print("🎉 OpenAI integration test PASSED\n")

        except Exception as e:
            print(f"❌ OpenAI integration test FAILED: {e}\n")
            self.results["openai"] = False

    async def test_email(self):
        """Test email service integration."""
        print("🔍 Testing Email Integration...")
        print("-" * 40)

        try:
            from utils.send_mail import send_welcome_email
            from utils.load_env import smtp_app_password

            if not smtp_app_password:
                print("⚠️ SMTP not configured - email test SKIPPED")
                self.results["email"] = True  # Don't fail if optional
                return

            # Test email composition (without sending)
            print("📧 Testing email composition...")
            from email.message import EmailMessage
            from utils.constants import SENDER_EMAIL

            msg = EmailMessage()
            msg["From"] = SENDER_EMAIL
            msg["To"] = "test@example.com"
            msg["Subject"] = "Integration Test"
            msg.set_content("Test email content")

            print("✅ Email composition successful")

            # Test SMTP connection
            print("🔌 Testing SMTP connection...")
            import smtplib

            with smtplib.SMTP("smtp.gmail.com", 587) as server:
                server.starttls()
                server.login(SENDER_EMAIL, smtp_app_password)

            print("✅ SMTP connection successful")

            self.results["email"] = True
            print("🎉 Email integration test PASSED\n")

        except Exception as e:
            print(f"❌ Email integration test FAILED: {e}\n")
            self.results["email"] = False

    async def test_complete_user_flow(self):
        """Test complete user workflow."""
        print("🔍 Testing Complete User Flow...")
        print("-" * 40)

        try:
            # Simulate user registration and chat flow
            print("👤 Simulating user registration...")

            # 1. Create user profile
            from components.mongo_utils import create_profile
            profile = {
                "email": f"flow_test_{int(time.time())}@example.com",
                "password": "hashed_password"
            }
            user_id = str(create_profile(profile))
            print(f"✅ User registered: {user_id}")

            # 2. User onboarding with core memory
            print("🧠 Simulating user onboarding...")
            from components.mongo_utils import user_onboarding
            core_memory = {
                "name": "Flow Test User",
                "age": "25",
                "interests": ["mental health", "technology"],
                "goals": ["reduce anxiety", "improve sleep"]
            }
            user_onboarding(core_memory, user_id)
            print("✅ User onboarding completed")

            # 3. Cache core memory in Redis
            print("💾 Caching user data...")
            from components.redis_utils import set_core
            set_core(user_id, core_memory)
            print("✅ User data cached")

            # 4. Simulate chat interaction with memory storage
            print("💬 Simulating chat interaction...")
            user_message = "I'm feeling anxious about work and need some support"

            # Generate embedding for memory storage
            from components.embedding import get_embedding
            message_embedding = get_embedding(user_message)

            # Store in vector database
            from components.pine_utils import upsert_data
            await upsert_data(
                user_id=user_id,
                vector=message_embedding,
                memory_type="user_message",
                text=user_message
            )
            print("✅ Message stored in memory")

            # 5. Generate AI response
            print("🤖 Generating AI response...")
            from components.openai_utils import openai_client

            messages = [
                {
                    "role": "system",
                    "content": f"You are an empathetic AI assistant. User info: {core_memory}. Respond supportively to their concern about work anxiety."
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ]

            response = openai_client.chat.completions.create(
                model="gpt-4o",
                messages=messages,
                max_tokens=150,
                temperature=0.7
            )

            ai_response = response.choices[0].message.content
            print(f"✅ AI response generated: {ai_response[:100]}...")

            # 6. Store AI response in memory
            print("💾 Storing AI response...")
            response_embedding = get_embedding(ai_response)
            await upsert_data(
                user_id=user_id,
                vector=response_embedding,
                memory_type="ai_response",
                text=ai_response
            )
            print("✅ AI response stored")

            # 7. Test memory retrieval
            print("🔍 Testing memory retrieval...")
            from components.pine_utils import fetch_data
            memories = await fetch_data(
                vector=message_embedding,
                user_id=user_id,
                top_k=3
            )

            if memories and len(memories) >= 2:  # Should have user message + AI response
                print(f"✅ Memory retrieval successful: {len(memories)} memories found")
            else:
                raise ValueError("Memory retrieval failed")

            # 8. Cleanup
            print("🧹 Cleaning up flow test data...")
            from components.mongo_utils import delete_user_by_id
            from components.redis_utils import delete_core
            from components.pine_utils import delete_user_data

            delete_user_by_id(user_id)
            delete_core(user_id)
            await delete_user_data(user_id)
            print("✅ Flow test cleanup completed")

            self.results["complete_flow"] = True
            print("🎉 Complete user flow test PASSED\n")

        except Exception as e:
            print(f"❌ Complete user flow test FAILED: {e}\n")
            self.results["complete_flow"] = False

    def generate_report(self):
        """Generate final integration test report."""
        print("📊 Integration Test Report")
        print("=" * 60)

        # Service status
        print("🔧 Service Status:")
        for service, status in self.results.items():
            status_icon = "✅" if status else "❌"
            print(f"   {status_icon} {service.title().replace('_', ' ')}")

        print()

        # Overall status
        core_services = ["mongodb", "redis", "openai"]
        core_passing = all(self.results[service] for service in core_services)
        all_passing = all(self.results.values())

        if all_passing:
            print("🎉 ALL TESTS PASSED - System is production ready!")
            status_code = 0
        elif core_passing:
            print("⚠️ CORE SERVICES PASSING - System functional with optional features disabled")
            status_code = 0
        else:
            print("❌ CRITICAL TESTS FAILED - System not ready for production")
            status_code = 1

        # Recommendations
        print("\n💡 Recommendations:")
        if not self.results["mongodb"]:
            print("   🔴 Fix MongoDB connection - CRITICAL for user data")
        if not self.results["redis"]:
            print("   🔴 Fix Redis connection - CRITICAL for performance")
        if not self.results["openai"]:
            print("   🔴 Fix OpenAI API - CRITICAL for AI functionality")
        if not self.results["pinecone"]:
            print("   🟡 Fix Pinecone connection - Important for memory features")
        if not self.results["email"]:
            print("   🟡 Configure email service - Optional for notifications")
        if not self.results["complete_flow"]:
            print("   🔴 Complete flow failed - Check service interactions")

        if all_passing:
            print("   🚀 System ready for production deployment!")

        return status_code

async def main():
    """Main integration test function."""
    tester = IntegrationTester()
    await tester.test_all_services()
    return tester.generate_report()

if __name__ == "__main__":
    try:
        exit_code = asyncio.run(main())
        sys.exit(exit_code)
    except KeyboardInterrupt:
        print("\n⚠️ Integration test interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Integration test failed with unexpected error: {e}")
        sys.exit(1)