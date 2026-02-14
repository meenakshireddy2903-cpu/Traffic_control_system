import logging 
import os
from config import LOG_DIR, LOG_FILE


"""
Logger configuration module for the Traffic Control System application.
This module sets up file-based logging with a predefined format.
"""

os.makedirs(LOG_DIR, exist_ok = True)

logging.basicConfig(
    filename=os.path.join(LOG_DIR, LOG_FILE),
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | Line:%(lineno)s | %(message)s"
)

logger: logging.Logger = logging.getLogger(__name__)
