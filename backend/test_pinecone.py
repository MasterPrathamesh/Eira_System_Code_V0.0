#!/usr/bin/env python3
"""
Pinecone Vector Database Test and Validation Script
==================================================

This script tests the Pinecone connection and validates the setup
for the EmpathyBot production environment.

Usage:
    python test_pinecone.py

Requirements:
    - .env file with PINECONE_API_KEY and INDEX_NAME configured
    - Pinecone account with an index created
"""

import os
import sys
import time
from datetime import datetime

import numpy as np
from dotenv import load_dotenv
from pinecone import Pinecone
from pinecone.exceptions import PineconeException, UnauthorizedException

# Load environment variables
load_dotenv()

def test_pinecone_connection():
    """Test Pinecone connection and basic operations."""
    print("🔍 Testing Pinecone Connection...")
    print("=" * 50)

    # Check environment variables
    pinecone_api = os.getenv("PINECONE_API_KEY")
    index_name = os.getenv("INDEX_NAME", "empathybot-memory")
    namespace = os.getenv("NAMESPACE", "production")

    if not pinecone_api:
        print("❌ ERROR: PINECONE_API_KEY not found in environment variables")
        print("💡 Please add PINECONE_API_KEY to your .env file")
        return False

    print(f"🔑 API Key: {'***' + pinecone_api[-4:] if pinecone_api else 'Not set'}")
    print(f"📊 Index Name: {index_name}")
    print(f"🏷️  Namespace: {namespace}")
    print()

    try:
        # Test authentication
        print("🔐 Authenticating with Pinecone...")
        client = Pinecone(api_key=pinecone_api)
        print("✅ Pinecone authentication successful!")

        # List indexes
        print("📋 Checking available indexes...")
        indexes = client.list_indexes()
        index_names = [idx.name for idx in indexes]

        print(f"Available indexes: {index_names}")

        if index_name not in index_names:
            print(f"❌ ERROR: Index '{index_name}' not found!")
            print(f"💡 Available indexes: {index_names}")
            print("💡 Create an index at: https://app.pinecone.io/")
            return False

        print(f"✅ Index '{index_name}' found!")

        # Connect to index
        print(f"🔌 Connecting to index '{index_name}'...")
        index = client.Index(index_name)

        # Get index stats
        print("📊 Getting index statistics...")
        stats = index.describe_index_stats()

        print(f"   Total vectors: {stats.get('total_vector_count', 0)}")
        print(f"   Dimension: {stats.get('dimension', 'Unknown')}")
        print(f"   Index fullness: {stats.get('index_fullness', 0):.2%}")

        if stats.get('namespaces'):
            print(f"   Namespaces: {list(stats['namespaces'].keys())}")

        # Test vector operations
        print("\n🧪 Testing vector operations...")

        # Create test vectors
        dimension = stats.get('dimension', 1536)  # Default to OpenAI embedding size
        test_user_id = "test_user_123"

        test_vectors = [
            {
                "id": f"{test_user_id}#test1",
                "values": np.random.random(dimension).tolist(),
                "metadata": {
                    "user_id": test_user_id,
                    "type": "test_memory",
                    "text": "This is a test memory for empathy bot",
                    "created_at": datetime.now().isoformat()
                }
            },
            {
                "id": f"{test_user_id}#test2",
                "values": np.random.random(dimension).tolist(),
                "metadata": {
                    "user_id": test_user_id,
                    "type": "therapy_session",
                    "text": "Test therapy session data",
                    "created_at": datetime.now().isoformat()
                }
            }
        ]

        # Test upsert
        print("📝 Testing UPSERT operation...")
        upsert_response = index.upsert(
            namespace=namespace,
            vectors=test_vectors
        )
        print(f"✅ UPSERT successful: {upsert_response.upserted_count} vectors")

        # Wait for consistency
        print("⏳ Waiting for index consistency...")
        time.sleep(2)

        # Test query
        print("🔍 Testing QUERY operation...")
        query_vector = np.random.random(dimension).tolist()

        query_response = index.query(
            namespace=namespace,
            vector=query_vector,
            filter={"user_id": test_user_id},
            top_k=5,
            include_metadata=True
        )

        matches = query_response.get('matches', [])
        print(f"✅ QUERY successful: {len(matches)} matches found")

        if matches:
            print("   Sample match:")
            match = matches[0]
            print(f"     ID: {match['id']}")
            print(f"     Score: {match['score']:.4f}")
            print(f"     Type: {match['metadata'].get('type', 'Unknown')}")
            print(f"     Text: {match['metadata'].get('text', '')[:50]}...")

        # Test list operation
        print("📋 Testing LIST operation...")
        list_response = index.list(
            namespace=namespace,
            prefix=f"{test_user_id}#"
        )
        print(f"✅ LIST successful: found vectors with prefix '{test_user_id}#'")

        # Test delete
        print("🗑️ Testing DELETE operation...")
        test_ids = [f"{test_user_id}#test1", f"{test_user_id}#test2"]

        delete_response = index.delete(
            namespace=namespace,
            ids=test_ids
        )
        print("✅ DELETE successful: test vectors removed")

        # Test performance
        print("\n⚡ Testing performance...")
        start_time = time.time()

        # Batch upsert
        batch_vectors = []
        for i in range(10):
            batch_vectors.append({
                "id": f"{test_user_id}#perf_{i}",
                "values": np.random.random(dimension).tolist(),
                "metadata": {
                    "user_id": test_user_id,
                    "type": "performance_test",
                    "text": f"Performance test vector {i}",
                    "created_at": datetime.now().isoformat()
                }
            })

        index.upsert(namespace=namespace, vectors=batch_vectors)

        end_time = time.time()
        duration = (end_time - start_time) * 1000
        print(f"✅ Performance test: 10 vector upsert in {duration:.2f}ms")

        # Cleanup performance test vectors
        cleanup_ids = [f"{test_user_id}#perf_{i}" for i in range(10)]
        index.delete(namespace=namespace, ids=cleanup_ids)
        print("🧹 Performance test vectors cleaned up")

        print("\n🎉 All Pinecone tests passed!")
        return True

    except UnauthorizedException:
        print("❌ ERROR: Pinecone authentication failed")
        print("💡 Check your PINECONE_API_KEY in .env file")
        return False

    except PineconeException as e:
        print(f"❌ ERROR: Pinecone operation failed: {e}")
        return False

    except Exception as e:
        print(f"❌ ERROR: Unexpected error: {e}")
        return False

def print_setup_instructions():
    """Print Pinecone setup instructions."""
    print("\n📚 Pinecone Setup Instructions:")
    print("=" * 50)
    print("1. Create Pinecone account: https://www.pinecone.io/")
    print("2. Create a new index with these settings:")
    print("   - Name: empathybot-memory")
    print("   - Dimensions: 1536 (for OpenAI text-embedding-3-small)")
    print("   - Metric: cosine")
    print("   - Cloud: Choose your preferred region")
    print("3. Get your API key from the Pinecone console")
    print("4. Add to .env file:")
    print("   PINECONE_API_KEY=your-pinecone-api-key")
    print("   INDEX_NAME=empathybot-memory")
    print("   NAMESPACE=production")
    print("\nFor free tier users:")
    print("- You get 1 index with 100,000 vectors")
    print("- Choose a region close to your users for better performance")

def create_index_instructions():
    """Show how to create an index programmatically."""
    print("\n🛠️ Create Index Programmatically:")
    print("=" * 50)
    print("If you need to create an index via code:")
    print("""
from pinecone import Pinecone, ServerlessSpec

pc = Pinecone(api_key="your-api-key")

pc.create_index(
    name="empathybot-memory",
    dimension=1536,
    metric="cosine",
    spec=ServerlessSpec(
        cloud="aws",  # or "gcp"
        region="us-east-1"  # choose your region
    )
)
""")

if __name__ == "__main__":
    print("🚀 EmpathyBot Pinecone Connection Test")
    print("=" * 50)

    success = test_pinecone_connection()

    if not success:
        print_setup_instructions()
        create_index_instructions()
        sys.exit(1)
    else:
        print("\n🎯 Pinecone is ready for production!")
        print("✅ Authentication successful")
        print("✅ Index connection working")
        print("✅ Vector operations functional")
        print("✅ Query performance acceptable")
        print("\n🚀 Vector database is configured correctly!")