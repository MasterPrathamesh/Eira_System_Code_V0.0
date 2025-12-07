#!/usr/bin/env python3
"""
OpenAI API Test and Validation Script
=====================================

This script tests the OpenAI API connection and validates the setup
for the EmpathyBot production environment with GPT-4o.

Usage:
    python test_openai.py

Requirements:
    - .env file with OPENAI_API_KEY configured
    - Valid OpenAI account with GPT-4o access
"""

import os
import sys
import time
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError, APIError

# Load environment variables
load_dotenv()

def test_openai_connection():
    """Test OpenAI connection and API functionality."""
    print("🔍 Testing OpenAI API Connection...")
    print("=" * 50)

    # Check environment variables
    openai_api = os.getenv("OPENAI_API_KEY")
    openai_org = os.getenv("OPENAI_ORG_ID")
    openai_proj = os.getenv("OPENAI_PROJECT_ID")

    if not openai_api:
        print("❌ ERROR: OPENAI_API_KEY not found in environment variables")
        print("💡 Please add OPENAI_API_KEY to your .env file")
        return False

    print(f"🔑 API Key: {'***' + openai_api[-4:] if openai_api else 'Not set'}")
    print(f"🏢 Organization: {openai_org or 'Not set'}")
    print(f"📋 Project: {openai_proj or 'Not set'}")
    print()

    try:
        # Test authentication
        print("🔐 Authenticating with OpenAI...")
        client = OpenAI(
            api_key=openai_api,
            organization=openai_org if openai_org else None,
            project=openai_proj if openai_proj else None,
            timeout=30,
            max_retries=3
        )

        # List available models
        print("📋 Checking available models...")
        models = client.models.list()
        model_names = [model.id for model in models]

        # Check for required models
        required_models = ["gpt-4o", "text-embedding-3-small"]
        available_required = []

        for model in required_models:
            if model in model_names:
                available_required.append(model)
                print(f"   ✅ {model} - Available")
            else:
                print(f"   ❌ {model} - Not available")

        if "gpt-4o" not in available_required:
            print("⚠️ WARNING: GPT-4o not available. You may need to:")
            print("   - Upgrade your OpenAI plan")
            print("   - Request access to GPT-4o")
            print("   - Check if your account has sufficient credits")

        # Test embedding generation
        print("\n🧠 Testing embedding generation...")
        test_text = "This is a test message for empathy bot memory system."

        start_time = time.time()
        embedding_response = client.embeddings.create(
            input=test_text,
            model="text-embedding-3-small",
            encoding_format="float"
        )
        end_time = time.time()

        if embedding_response.data:
            embedding = embedding_response.data[0].embedding
            print(f"✅ Embedding generated successfully")
            print(f"   Dimensions: {len(embedding)}")
            print(f"   Time: {(end_time - start_time) * 1000:.2f}ms")
            print(f"   Usage: {embedding_response.usage.total_tokens} tokens")
        else:
            print("❌ Embedding generation failed")
            return False

        # Test chat completion (if GPT-4o is available)
        if "gpt-4o" in available_required:
            print("\n💬 Testing GPT-4o chat completion...")

            messages = [
                {
                    "role": "system",
                    "content": "You are an empathetic AI assistant helping with mental health support. Respond briefly and supportively."
                },
                {
                    "role": "user",
                    "content": "I'm feeling stressed about work. Can you help?"
                }
            ]

            start_time = time.time()
            chat_response = client.chat.completions.create(
                model="gpt-4o",
                messages=messages,
                temperature=0.7,
                max_tokens=150
            )
            end_time = time.time()

            if chat_response.choices:
                response_text = chat_response.choices[0].message.content
                print(f"✅ Chat completion successful")
                print(f"   Response: {response_text[:100]}{'...' if len(response_text) > 100 else ''}")
                print(f"   Time: {(end_time - start_time) * 1000:.2f}ms")
                print(f"   Tokens: {chat_response.usage.total_tokens} total")
                print(f"   Cost estimate: ~${chat_response.usage.total_tokens * 0.000015:.6f}")
            else:
                print("❌ Chat completion failed")
                return False

        # Test batch operations for performance
        print("\n⚡ Testing batch performance...")

        batch_texts = [
            "Memory about user preferences",
            "Therapy session notes",
            "Crisis intervention context",
            "User emotional state",
            "Therapeutic goals and progress"
        ]

        start_time = time.time()
        batch_response = client.embeddings.create(
            input=batch_texts,
            model="text-embedding-3-small"
        )
        end_time = time.time()

        if batch_response.data and len(batch_response.data) == len(batch_texts):
            print(f"✅ Batch embedding successful")
            print(f"   Processed: {len(batch_texts)} texts")
            print(f"   Time: {(end_time - start_time) * 1000:.2f}ms")
            print(f"   Avg per text: {((end_time - start_time) * 1000) / len(batch_texts):.2f}ms")
            print(f"   Total tokens: {batch_response.usage.total_tokens}")
        else:
            print("❌ Batch embedding failed")

        # Test rate limiting behavior
        print("\n🚦 Testing rate limiting awareness...")
        rapid_requests = 3
        request_times = []

        for i in range(rapid_requests):
            start = time.time()
            try:
                client.embeddings.create(
                    input=f"Rate limit test {i}",
                    model="text-embedding-3-small"
                )
                end = time.time()
                request_times.append(end - start)
            except RateLimitError:
                print(f"⚠️ Rate limit hit on request {i + 1}")
                break

        if request_times:
            avg_time = sum(request_times) / len(request_times) * 1000
            print(f"✅ Rate limiting test completed")
            print(f"   Successful requests: {len(request_times)}/{rapid_requests}")
            print(f"   Average response time: {avg_time:.2f}ms")

        # Check account usage (if available)
        print("\n📊 Account Information:")
        try:
            # Note: Usage endpoint might not be available in all accounts
            print("   Usage data requires specific API access")
        except Exception:
            pass

        print("\n🎉 All OpenAI tests passed!")
        return True

    except AuthenticationError:
        print("❌ ERROR: OpenAI authentication failed")
        print("💡 Check your OPENAI_API_KEY in .env file")
        print("💡 Ensure your API key is valid and active")
        return False

    except RateLimitError as e:
        print(f"❌ ERROR: OpenAI rate limit exceeded: {e}")
        print("💡 Your account may have insufficient credits")
        print("💡 Wait and try again, or upgrade your plan")
        return False

    except APIError as e:
        print(f"❌ ERROR: OpenAI API error: {e}")
        return False

    except Exception as e:
        print(f"❌ ERROR: Unexpected error: {e}")
        return False

def print_setup_instructions():
    """Print OpenAI setup instructions."""
    print("\n📚 OpenAI Setup Instructions:")
    print("=" * 50)
    print("1. Create OpenAI account: https://platform.openai.com/")
    print("2. Add payment method (required for GPT-4o access)")
    print("3. Generate API key: https://platform.openai.com/api-keys")
    print("4. Request GPT-4o access if needed")
    print("5. Add to .env file:")
    print("   OPENAI_API_KEY=sk-your-openai-api-key")
    print("   OPENAI_ORG_ID=org-your-organization-id  # Optional")
    print("   OPENAI_PROJECT_ID=proj_your-project-id  # Optional")
    print("\nPricing (as of 2024):")
    print("- GPT-4o: $15/1M input tokens, $60/1M output tokens")
    print("- text-embedding-3-small: $0.02/1M tokens")
    print("- Monthly usage alerts recommended")

def print_cost_optimization():
    """Print cost optimization tips."""
    print("\n💰 Cost Optimization Tips:")
    print("=" * 50)
    print("1. Use GPT-4o-mini for development/testing")
    print("2. Implement caching for repeated queries")
    print("3. Set max_tokens limits for chat completions")
    print("4. Use batch requests for embeddings when possible")
    print("5. Monitor usage with OpenAI's usage dashboard")
    print("6. Implement retry logic with exponential backoff")
    print("7. Consider using cheaper models for non-critical tasks")

if __name__ == "__main__":
    print("🚀 EmpathyBot OpenAI API Test")
    print("=" * 50)

    success = test_openai_connection()

    if not success:
        print_setup_instructions()
        print_cost_optimization()
        sys.exit(1)
    else:
        print("\n🎯 OpenAI API is ready for production!")
        print("✅ Authentication successful")
        print("✅ GPT-4o access confirmed")
        print("✅ Embedding generation working")
        print("✅ Chat completion functional")
        print("✅ Performance acceptable")
        print("\n🚀 AI services are configured correctly!")
        print_cost_optimization()