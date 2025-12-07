import json
import ssl

from redis import Redis
from redis.exceptions import ConnectionError, TimeoutError, AuthenticationError

from utils.constants import REDIS_EXP
from utils.load_env import redis_host, redis_pass
from utils.logger_config import logger

def get_redis_client():
    """Get Redis client with proper error handling."""
    if not redis_host:
        raise ValueError("REDIS_HOST environment variable is not set")

    try:
        # Determine SSL settings based on host
        use_ssl = "redislabs.com" in redis_host or "redis.com" in redis_host

        client = Redis(
            host=redis_host,
            port=6379,
            password=redis_pass,
            ssl=use_ssl,
            ssl_check_hostname=False if use_ssl else None,
            ssl_cert_reqs=ssl.CERT_NONE if use_ssl else None,
            socket_timeout=5,
            socket_connect_timeout=5,
            retry_on_timeout=True,
            health_check_interval=30,
            decode_responses=False  # We handle encoding manually
        )

        # Test the connection
        client.ping()
        logger.info("Redis connection established successfully")
        return client

    except AuthenticationError:
        logger.error("Redis authentication failed - check your password")
        raise
    except ConnectionError as e:
        logger.error(f"Redis connection failed: {e}")
        raise
    except TimeoutError:
        logger.error("Redis connection timeout - check your host and network")
        raise
    except Exception as e:
        logger.error(f"Redis initialization error: {e}")
        raise

# Initialize Redis with proper error handling
try:
    redis_client = get_redis_client()
except Exception as e:
    logger.error(f"Failed to initialize Redis: {e}")
    # Don't raise here to prevent import errors
    redis_client = None


def set_core(user_id: str, core: dict) -> None:
    """Redis util function to set core memory."""
    if not redis_client:
        logger.error("Redis client not initialized")
        raise ConnectionError("Redis not available")

    if not user_id or not isinstance(core, dict):
        raise ValueError("Invalid user_id or core data")

    key = f'core:{user_id}'
    try:
        redis_client.set(
            name=key,
            value=json.dumps(core),
            ex=REDIS_EXP
        )
        logger.debug(f"Core memory set for user: {user_id}")

    except Exception as e:
        logger.error(f"Error setting core memory for user {user_id}: {e}")
        raise e
    
def get_core(user_id: str) -> dict:
    """Redis util function to get core memory."""
    if not redis_client:
        logger.error("Redis client not initialized")
        return None  # Graceful degradation

    if not user_id:
        raise ValueError("Invalid user_id")

    key = f'core:{user_id}'
    try:
        core_memory = redis_client.get(key)
        if core_memory:
            return json.loads(core_memory.decode("utf-8"))
        else:
            logger.debug(f"No core memory found for user: {user_id}")
            return None

    except json.JSONDecodeError as e:
        logger.error(f"JSON decode error for user {user_id}: {e}")
        return None
    except Exception as e:
        logger.error(f"Error getting core memory for user {user_id}: {e}")
        return None  # Graceful degradation
    
def delete_core(user_id: str):
    """Redis util function to get core memory."""
    key = f'core:{user_id}'
    try:
        redis_client.delete(
            key
        )

    except Exception as e:
        raise e

# Therapy state management
def set_therapy_state(user_id: str, therapy_state: dict) -> None:
    """Redis util function to set therapy state."""
    key = f'therapy_state:{user_id}'
    try:
        redis_client.set(
            name=key,
            value=json.dumps(therapy_state),
            ex=REDIS_EXP * 24  # Therapy state lasts longer (24 hours)
        )
    except Exception as e:
        raise e

def get_therapy_state(user_id: str) -> dict:
    """Redis util function to get therapy state."""
    key = f'therapy_state:{user_id}'
    try:
        therapy_state = redis_client.get(key)
        if therapy_state:
            return json.loads(therapy_state.decode("utf-8"))
        else:
            return None
    except Exception as e:
        raise e

def delete_therapy_state(user_id: str):
    """Redis util function to delete therapy state."""
    key = f'therapy_state:{user_id}'
    try:
        redis_client.delete(key)
    except Exception as e:
        raise e
    