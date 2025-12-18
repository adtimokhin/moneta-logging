"""
Logging Configuration for Moneta Platform Services.

This module provides environment-based logging configuration, format standards,
and utility functions for the Moneta platform.

Environment Variables:
    LOG_LEVEL: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
    LOG_OUTPUT: Output destination ('console', 'file', 'both')
    LOG_FILE_PATH: Path to log file (when output includes 'file')

Log Message Format:
    [COMPONENT] Action description | key1=value1 | key2=value2

Component Tags:
    REQUEST, RESPONSE, AUTH, DATABASE, EXTERNAL, BUSINESS, SYSTEM
"""

import logging
import os
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv

load_dotenv()

# Default format for console output
DEFAULT_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'

# Detailed format for file output
DETAILED_FORMAT = (
    '%(asctime)s | %(levelname)-8s | %(name)s | '
    '%(filename)s:%(lineno)d | %(message)s'
)

# JSON-like format for structured logging
STRUCTURED_FORMAT = (
    '{"timestamp": "%(asctime)s", "level": "%(levelname)s", '
    '"logger": "%(name)s", "message": "%(message)s"}'
)

# Performance thresholds in milliseconds
SLOW_REQUEST_THRESHOLD_MS = 1000
VERY_SLOW_REQUEST_THRESHOLD_MS = 5000
SLOW_QUERY_THRESHOLD_MS = 500
SLOW_EXTERNAL_CALL_THRESHOLD_MS = 2000

# Response size threshold in bytes (1MB)
LARGE_RESPONSE_THRESHOLD_BYTES = 1024 * 1024

# Log file settings
DEFAULT_LOG_FILE_PATH = 'logs/app.log'
DEFAULT_LOG_FILE_MAX_BYTES = 10 * 1024 * 1024  # 10MB
DEFAULT_LOG_FILE_BACKUP_COUNT = 5

# Valid logging levels mapping
LOG_LEVEL_MAP = {
    'DEBUG': logging.DEBUG,
    'INFO': logging.INFO,
    'WARNING': logging.WARNING,
    'ERROR': logging.ERROR,
    'CRITICAL': logging.CRITICAL,
}

# Valid output modes
LOG_OUTPUT_CONSOLE = 'console'
LOG_OUTPUT_FILE = 'file'
LOG_OUTPUT_BOTH = 'both'


def get_log_level_from_env() -> int:
    """
    Get logging level from LOG_LEVEL environment variable.

    Returns:
        int: Logging level (defaults to INFO if not set or invalid)
    """
    level_str = os.getenv('LOG_LEVEL', 'INFO').upper()
    return LOG_LEVEL_MAP.get(level_str, logging.INFO)


def get_log_output_from_env() -> str:
    """
    Get logging output mode from LOG_OUTPUT environment variable.

    Returns:
        str: Output mode ('console', 'file', or 'both')
    """
    output = os.getenv('LOG_OUTPUT', LOG_OUTPUT_CONSOLE).lower()
    if output not in (LOG_OUTPUT_CONSOLE, LOG_OUTPUT_FILE, LOG_OUTPUT_BOTH):
        return LOG_OUTPUT_CONSOLE
    return output


def get_log_file_path_from_env() -> str:
    """
    Get log file path from LOG_FILE_PATH environment variable.

    Returns:
        str: Path to log file (defaults to 'logs/app.log')
    """
    return os.getenv('LOG_FILE_PATH', DEFAULT_LOG_FILE_PATH)


def configure_logging(
    level: Optional[int] = None,
    log_format: str = DETAILED_FORMAT,
    output: Optional[str] = None,
    file_path: Optional[str] = None,
    max_bytes: int = DEFAULT_LOG_FILE_MAX_BYTES,
    backup_count: int = DEFAULT_LOG_FILE_BACKUP_COUNT,
) -> None:
    """
    Configure the root logger with settings from environment variables or parameters.

    Environment Variables:
        LOG_LEVEL: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        LOG_OUTPUT: Output destination ('console', 'file', 'both')
        LOG_FILE_PATH: Path to log file (when output includes 'file')

    Args:
        level: Logging level (overrides LOG_LEVEL env var if provided)
        log_format: Format string for log messages
        output: Output destination (overrides LOG_OUTPUT env var if provided)
        file_path: Path to log file (overrides LOG_FILE_PATH env var if provided)
        max_bytes: Maximum log file size before rotation (default: 10MB)
        backup_count: Number of backup files to keep (default: 5)
    """
    # Get settings from env vars or use provided parameters
    effective_level = level if level is not None else get_log_level_from_env()
    effective_output = output if output is not None else get_log_output_from_env()
    effective_file_path = file_path if file_path is not None else get_log_file_path_from_env()

    # Get the root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(effective_level)

    # Clear existing handlers
    root_logger.handlers.clear()

    # Create formatter
    formatter = logging.Formatter(log_format)

    # Add console handler if needed
    if effective_output in (LOG_OUTPUT_CONSOLE, LOG_OUTPUT_BOTH):
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(effective_level)
        console_handler.setFormatter(formatter)
        root_logger.addHandler(console_handler)

    # Add file handler if needed
    if effective_output in (LOG_OUTPUT_FILE, LOG_OUTPUT_BOTH):
        # Ensure log directory exists
        log_path = Path(effective_file_path)
        log_path.parent.mkdir(parents=True, exist_ok=True)

        file_handler = RotatingFileHandler(
            effective_file_path,
            maxBytes=max_bytes,
            backupCount=backup_count,
        )
        file_handler.setLevel(effective_level)
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)

    # Log the configuration (only if at least one handler exists)
    if root_logger.handlers:
        root_logger.debug(
            '[SYSTEM] Logging configured | level=%s | output=%s | file_path=%s',
            logging.getLevelName(effective_level),
            effective_output,
            effective_file_path if effective_output != LOG_OUTPUT_CONSOLE else 'N/A',
        )


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance with the specified name.

    Use this function to create loggers for different components:
        logger = get_logger(__name__)
        logger = get_logger("app.routers.company")

    Args:
        name: Logger name (typically __name__ or component path)

    Returns:
        Configured logger instance
    """
    return logging.getLogger(name)


def mask_sensitive_value(value: str, visible_chars: int = 4) -> str:
    """
    Mask a sensitive value, showing only the last few characters.

    Args:
        value: The sensitive value to mask
        visible_chars: Number of characters to show at the end

    Returns:
        Masked string (e.g., "****1234")
    """
    if not value or len(value) <= visible_chars:
        return '***'
    return '*' * (len(value) - visible_chars) + value[-visible_chars:]


def mask_authorization_header(auth_header: Optional[str]) -> str:
    """
    Mask an Authorization header value for safe logging.

    Args:
        auth_header: The Authorization header value

    Returns:
        Masked authorization value (e.g., "Bearer ***...")
    """
    if not auth_header:
        return '[none]'
    if auth_header.startswith('Bearer '):
        return 'Bearer ***...'
    return '***...'
