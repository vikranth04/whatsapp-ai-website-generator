import logging
import sys

# Configure logger to handle unicode characters safely in terminal
def setup_logger():
    logger = logging.getLogger("WhatsApp AI Website Generator")
    logger.setLevel(logging.INFO)

    # Use a handler that forces utf-8 encoding for the stream
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))

    if not logger.handlers:
        logger.addHandler(handler)

    return logger

logger = setup_logger()
