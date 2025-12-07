from openai import AuthenticationError, RateLimitError, APIError

from components.openai_utils import openai_client
from utils.constants import EMBEDDING_MODEL
from utils.logger_config import logger

def get_embedding(text: str) -> list:
    """OpenAI text to embedding function with proper error handling."""
    if not openai_client:
        logger.error("OpenAI client not initialized")
        raise ValueError("OpenAI not available")

    if not text or not isinstance(text, str):
        raise ValueError("Text must be a non-empty string")

    # Limit text length to avoid API limits
    text = text[:8000]  # OpenAI embedding limit

    try:
        response = openai_client.embeddings.create(
            input=text,
            model=EMBEDDING_MODEL,
            encoding_format="float"
        )

        if not response.data or len(response.data) == 0:
            raise ValueError("No embedding data returned from OpenAI")

        embedding = response.data[0].embedding
        logger.debug(f"Generated embedding for text length: {len(text)}")
        return embedding

    except AuthenticationError:
        logger.error("OpenAI authentication failed during embedding generation")
        raise
    except RateLimitError as e:
        logger.error(f"OpenAI rate limit exceeded: {e}")
        raise
    except APIError as e:
        logger.error(f"OpenAI API error during embedding: {e}")
        raise
    except Exception as e:
        logger.error(f"Unexpected error during embedding generation: {e}")
        raise