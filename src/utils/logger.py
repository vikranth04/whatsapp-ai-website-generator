import logging
import sys

# Configure logger
logger = logging.getLogger("WhatsApp AI Website Generator")
logger.setLevel(logging.INFO)

formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')

# Console handler
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(formatter)
logger.addHandler(console_handler)

# File handler
file_handler = logging.FileHandler("server.log")
file_handler.setFormatter(formatter)
logger.addHandler(file_handler)
