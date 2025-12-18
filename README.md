# moneta-logging

Shared logging configuration and middleware for Moneta platform services.

## Installation

```bash
# Install base package
pip install moneta-logging

# Install with FastAPI middleware support
pip install moneta-logging[fastapi]
```

For local development, install in editable mode:

```bash
pip install -e /path/to/moneta-packages/moneta-logging[fastapi]
```

## Configuration

Configure logging through environment variables in your `.env` file:

| Variable | Description | Options | Default |
|----------|-------------|---------|---------|
| `LOG_LEVEL` | Logging verbosity level | `DEBUG`, `INFO`, `WARNING`, `ERROR`, `CRITICAL` | `INFO` |
| `LOG_OUTPUT` | Where to send log output | `console`, `file`, `both` | `console` |
| `LOG_FILE_PATH` | Path to log file | Any valid file path | `logs/app.log` |

### Example `.env`

```bash
LOG_LEVEL="INFO"
LOG_OUTPUT="both"
LOG_FILE_PATH="logs/moneta.log"
```

## Usage

### Basic Logging Configuration

```python
from moneta_logging import configure_logging

# Configure from environment variables
configure_logging()

# Or override with specific settings
configure_logging(level=logging.DEBUG, output="console")
```

### FastAPI Middleware

```python
from fastapi import FastAPI
from moneta_logging import configure_logging
from moneta_logging.middleware import RequestLoggingMiddleware

app = FastAPI()

# Configure logging
configure_logging()

# Add request logging middleware
app.add_middleware(RequestLoggingMiddleware)
```

### Getting a Logger

```python
import logging

# Standard Python logging
logger = logging.getLogger(__name__)

# Or use the helper function
from moneta_logging import get_logger
logger = get_logger(__name__)
```

### Masking Sensitive Data

```python
from moneta_logging import mask_sensitive_value, mask_authorization_header

# Mask general values (shows last 4 chars)
masked = mask_sensitive_value("1234567890")  # "******7890"

# Mask authorization headers
masked = mask_authorization_header("Bearer eyJhbG...")  # "Bearer ***..."
```

## Log Message Format

All log messages follow this standardized format:

```
[COMPONENT] Action description | key1=value1 | key2=value2
```

### Component Tags

| Tag | Usage |
|-----|-------|
| `[REQUEST]` | Incoming HTTP request information |
| `[RESPONSE]` | Outgoing HTTP response information |
| `[BUSINESS]` | Business logic operations |
| `[AUTH]` | Authentication and authorization events |
| `[DATABASE]` | Database operations |
| `[EXTERNAL]` | External service calls |
| `[SYSTEM]` | System-level events |

### Examples

```python
logger.info('[BUSINESS] User created | user_id=%s | email=%s', user.id, user.email)
logger.warning('[AUTH] Login failed | email=%s | reason=invalid_password', email)
logger.error('[DATABASE] Query failed | table=%s | error=%s', table, str(e))
```

## Performance Thresholds

The middleware automatically logs warnings based on these thresholds:

| Metric | Warning Threshold | Error Threshold |
|--------|-------------------|-----------------|
| Request duration | > 1000ms | > 5000ms |
| Response size | > 1MB | - |

## License

MIT
