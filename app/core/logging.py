# app/core/logging.py
import logging

# Basic logger configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

logger = logging.getLogger("hiring_api")
def setup_logging():
    return logger
