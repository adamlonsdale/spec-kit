import sys
import logging
import json
from typing import Any

def configure_logging(verbose: bool = False, json_logs: bool = False):
    """
    Configure logging for the MCP server.
    
    Args:
        verbose: If True, set log level to DEBUG. Otherwise INFO.
        json_logs: If True, output logs in JSON format to stderr.
    """
    level = logging.DEBUG if verbose else logging.INFO
    
    # Check environment variable override
    import os
    env_level = os.environ.get("SPECIFY_MCP_LOG_LEVEL")
    if env_level:
        level = getattr(logging, env_level.upper(), level)
        
    root_logger = logging.getLogger()
    root_logger.setLevel(level)
    
    handler = logging.StreamHandler(sys.stderr)
    
    if json_logs:
        formatter = JsonFormatter()
    else:
        formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        
    handler.setFormatter(formatter)
    root_logger.addHandler(handler)

class JsonFormatter(logging.Formatter):
    """Format logs as JSON objects."""
    
    def format(self, record: logging.LogRecord) -> str:
        log_obj: dict[str, Any] = {
            "timestamp": self.formatTime(record, self.datefmt),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        
        if record.exc_info:
            log_obj["exception"] = self.formatException(record.exc_info)
            
        return json.dumps(log_obj)
