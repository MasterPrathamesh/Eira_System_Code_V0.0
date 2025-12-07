from openai import OpenAI, AuthenticationError, RateLimitError, APIError

from utils.load_env import openai_api, openai_org, openai_proj
from utils.logger_config import logger

def get_openai_client():
    """Get OpenAI client with proper error handling."""
    if not openai_api:
        raise ValueError("OPENAI_API_KEY environment variable is not set")

    try:
        client = OpenAI(
            api_key=openai_api,
            organization=openai_org if openai_org else None,
            project=openai_proj if openai_proj else None,
            timeout=30,  # 30 second timeout
            max_retries=3  # Retry failed requests
        )

        # Test the connection
        models = client.models.list()
        logger.info("OpenAI client initialized successfully")
        return client

    except AuthenticationError:
        logger.error("OpenAI authentication failed - check your API key")
        raise
    except Exception as e:
        logger.error(f"OpenAI client initialization error: {e}")
        raise

# Initialize OpenAI client with proper error handling
try:
    openai_client = get_openai_client()
except Exception as e:
    logger.error(f"Failed to initialize OpenAI: {e}")
    # Don't raise here to prevent import errors
    openai_client = None