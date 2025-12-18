"""
Moneta Logging - Shared logging configuration for Moneta platform services.

This package provides:
- Environment-based logging configuration
- FastAPI request logging middleware
- Utility functions for sensitive data masking
- Standardized log formats and thresholds
"""

from moneta_logging.config import (
    # Configuration functions
    configure_logging,
    get_logger,
    get_log_level_from_env,
    get_log_output_from_env,
    get_log_file_path_from_env,
    # Masking utilities
    mask_sensitive_value,
    mask_authorization_header,
    # Format strings
    DEFAULT_FORMAT,
    DETAILED_FORMAT,
    STRUCTURED_FORMAT,
    # Threshold constants
    SLOW_REQUEST_THRESHOLD_MS,
    VERY_SLOW_REQUEST_THRESHOLD_MS,
    SLOW_QUERY_THRESHOLD_MS,
    SLOW_EXTERNAL_CALL_THRESHOLD_MS,
    LARGE_RESPONSE_THRESHOLD_BYTES,
    # Output mode constants
    LOG_OUTPUT_CONSOLE,
    LOG_OUTPUT_FILE,
    LOG_OUTPUT_BOTH,
)

__version__ = "0.1.0"

__all__ = [
    # Version
    "__version__",
    # Configuration functions
    "configure_logging",
    "get_logger",
    "get_log_level_from_env",
    "get_log_output_from_env",
    "get_log_file_path_from_env",
    # Masking utilities
    "mask_sensitive_value",
    "mask_authorization_header",
    # Format strings
    "DEFAULT_FORMAT",
    "DETAILED_FORMAT",
    "STRUCTURED_FORMAT",
    # Threshold constants
    "SLOW_REQUEST_THRESHOLD_MS",
    "VERY_SLOW_REQUEST_THRESHOLD_MS",
    "SLOW_QUERY_THRESHOLD_MS",
    "SLOW_EXTERNAL_CALL_THRESHOLD_MS",
    "LARGE_RESPONSE_THRESHOLD_BYTES",
    # Output mode constants
    "LOG_OUTPUT_CONSOLE",
    "LOG_OUTPUT_FILE",
    "LOG_OUTPUT_BOTH",
]
