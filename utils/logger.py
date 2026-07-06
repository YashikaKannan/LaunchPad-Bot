"""
Logging configuration for LaunchPad Bot.
Provides console and file logging.
"""

import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from app.config import Config

# Create logs directory if it doesn't exist
LOGS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs")

def setup_logger(name: str = "launchpad_bot") -> logging.Logger:
    """
    Sets up a structured logger that writes both to stdout and a rolling log file.
    
    Args:
        name (str): The name of the logger. Default is "launchpad_bot".
        
    Returns:
        logging.Logger: The configured Logger instance.
    """
    logger = logging.getLogger(name)
    
    # Avoid adding handlers multiple times if setup_logger is called repeatedly
    if logger.handlers:
        return logger

    # Determine logging level from config
    level = logging.DEBUG if Config.is_debug() else logging.INFO
    logger.setLevel(level)

    # Standard formatter for structured/readable logs
    log_format = logging.Formatter(
        "[%(asctime)s] %(levelname)s [%(name)s.%(funcName)s:%(lineno)d] - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # 1. Console Handler (stdout)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(level)
    console_handler.setFormatter(log_format)
    logger.addHandler(console_handler)

    # 2. File Handler (with rotation to prevent disk bloat)
    try:
        os.makedirs(LOGS_DIR, exist_ok=True)
        log_file = os.path.join(LOGS_DIR, "launchpad_bot.log")
        file_handler = RotatingFileHandler(
            log_file,
            maxBytes=5 * 1024 * 1024,  # 5 MB
            backupCount=3,
            encoding="utf-8"
        )
        file_handler.setLevel(level)
        file_handler.setFormatter(log_format)
        logger.addHandler(file_handler)
    except Exception as e:
        # Fallback if logs directory is read-only or file creation fails
        print(f"Warning: Failed to initialize file logger: {e}", file=sys.stderr)

    return logger

# Create default logger instance
logger = setup_logger()
