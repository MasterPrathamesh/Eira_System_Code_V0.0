EMBEDDING_MODEL = "text-embedding-3-small"
OPENAI_MODEL = "gpt-4o"  # Updated to GPT-4o for production
REDIS_EXP = 3600 
ROUTE_PREFIX = "/api/v0"

SKIP_FIELDS_LOGGER = (
    "args",
    "exc_info",
    "exc_text",
    "stack_info",
    "msg",
    "levelname",
    "levelno",
    "pathname",
    "filename",
    "module",
    "created",
    "msecs",
    "relativeCreated",
    "thread",
    "threadName",
    "processName",
    "process",
    "name",
    "lineno",
    "funcName",
)

# Email configuration - should be set via environment variable
SENDER_EMAIL = "empathybot@athams.com"  # Update this in production