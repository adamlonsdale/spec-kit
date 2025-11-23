from typing import List

SENSITIVE_ACTIONS = ["write_file", "execute_command"]

def needs_confirmation(action: str) -> bool:
    """
    Check if an action requires user confirmation (sampling).
    """
    return action in SENSITIVE_ACTIONS

def request_sampling(message: str):
    """
    Placeholder for requesting sampling/confirmation via MCP.
    In a real implementation, this would interact with the client's sampling capability.
    """
    # TODO: Implement actual MCP sampling request
    pass
