import random
import string
from datetime import datetime

from pinecone import Pinecone
from pinecone.exceptions import PineconeException, UnauthorizedException

from utils.load_env import pinecone_api, pinecone_namespace, pinecone_index
from utils.logger_config import logger

def get_pinecone_client():
    """Get Pinecone client with proper error handling."""
    if not pinecone_api:
        raise ValueError("PINECONE_API_KEY environment variable is not set")

    try:
        client = Pinecone(api_key=pinecone_api)
        logger.info("Pinecone client initialized successfully")
        return client

    except UnauthorizedException:
        logger.error("Pinecone authentication failed - check your API key")
        raise
    except Exception as e:
        logger.error(f"Pinecone client initialization error: {e}")
        raise

def get_pinecone_index(client):
    """Get Pinecone index with proper error handling."""
    index_name = pinecone_index or "empathybot-memory"

    try:
        # Check if index exists
        indexes = client.list_indexes()
        index_names = [idx.name for idx in indexes]

        if index_name not in index_names:
            logger.error(f"Index '{index_name}' not found. Available indexes: {index_names}")
            raise ValueError(f"Pinecone index '{index_name}' does not exist")

        index = client.Index(index_name)
        logger.info(f"Connected to Pinecone index: {index_name}")
        return index

    except Exception as e:
        logger.error(f"Error connecting to Pinecone index '{index_name}': {e}")
        raise

# Initialize Pinecone with proper error handling
try:
    pine_client = get_pinecone_client()
    index = get_pinecone_index(pine_client)
except Exception as e:
    logger.error(f"Failed to initialize Pinecone: {e}")
    # Don't raise here to prevent import errors
    pine_client = None
    index = None

def _generate_id(length=7):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=length))

async def upsert_data(
    user_id: str,
    vector: list,
    memory_type: str,
    text: str
) -> None:
    """Pinecone Util Function to append new vector to the db."""
    if not index:
        logger.error("Pinecone index not initialized")
        raise ValueError("Pinecone not available")

    if not user_id or not vector or not text:
        raise ValueError("user_id, vector, and text are required")

    if not isinstance(vector, list) or len(vector) == 0:
        raise ValueError("vector must be a non-empty list")

    try:
        vector_id = f"{user_id}#{_generate_id()}"
        namespace = pinecone_namespace or "default"

        result = index.upsert(
            namespace=namespace,
            vectors=[
                {
                    "id": vector_id,
                    "values": vector,
                    "metadata": {
                        "user_id": user_id,
                        "type": memory_type or "memory",
                        "text": text[:1000],  # Limit text length
                        "created_at": datetime.now().isoformat()
                    }
                }
            ]
        )

        logger.debug(f"Vector upserted successfully: {vector_id}")

    except PineconeException as e:
        logger.error(f"Pinecone upsert error for user {user_id}: {e}")
        raise e
    except Exception as e:
        logger.error(f"Unexpected error during upsert for user {user_id}: {e}")
        raise e
    
async def fetch_data(
    vector: list,
    user_id: str,
    top_k: int = 3
) -> list:
    """Pinecone util function to perform similarity search in the db."""
    try:
        metadata_filter = {
            "user_id": user_id
        }

        result = index.query(
            namespace=pinecone_namespace,
            vector=vector,
            filter=metadata_filter,
            top_k=top_k,
            include_metadata=True
        )

        return result.get("matches", [])
    
    except Exception as e:
        raise e
    

async def list_data(
    user_id: str 
):
    """Pinecone util function to list all the vector assisiated to the user."""
    try:
        result = index.list(
            namespace=pinecone_namespace,
            prefix=f"{user_id}#"
        )

        return result
    
    except Exception as e:
        raise e


async def delete_data_by_id(
    ids: list[str]
) -> None:
    """Pinecone util function to delete the vector by id."""
    try:
        index.delete(
            namespace=pinecone_namespace,
            ids=ids
        )
    except Exception as e:
        raise e
    

async def delete_user_data(
    user_id: str
) -> None:
    """Pinecone util function to delete all vector of user."""
    try:
        for ids in index.list(prefix=f'{user_id}#', namespace=pinecone_namespace):
            index.delete(ids=ids, namespace=pinecone_namespace)

    except Exception as e:
        raise e