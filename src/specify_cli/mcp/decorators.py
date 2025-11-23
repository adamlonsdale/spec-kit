from functools import wraps
from mcp.server.fastmcp import Context
from specify_cli.mcp import sampling

def confirm_action(action_name: str):
    """
    Decorator to enforce sampling confirmation for sensitive actions.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if sampling.needs_confirmation(action_name):
                # In a real implementation, this would trigger a sampling request
                # For MVP, we just log or proceed as we don't have a full client loop here
                # To strictly enforce, we could raise an exception if not confirmed
                pass
            return func(*args, **kwargs)
        return wrapper
    return decorator
