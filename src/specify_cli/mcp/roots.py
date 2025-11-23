import os
from pathlib import Path
from typing import List

def get_roots(cwd: Path = None) -> List[Path]:
    """
    Get the allowed roots for the MCP server.
    Currently, this is just the current working directory.
    
    Args:
        cwd: Current working directory. If None, uses Path.cwd().
        
    Returns:
        List of allowed root paths.
    """
    if cwd is None:
        cwd = Path.cwd()
    return [cwd]

def is_path_allowed(path: Path, roots: List[Path]) -> bool:
    """
    Check if a path is within one of the allowed roots.
    
    Args:
        path: Path to check.
        roots: List of allowed roots.
        
    Returns:
        True if path is within a root, False otherwise.
    """
    resolved_path = path.resolve()
    for root in roots:
        try:
            resolved_path.relative_to(root.resolve())
            return True
        except ValueError:
            continue
    return False

def is_write_allowed(path: Path, roots: List[Path]) -> bool:
    """
    Check if writing to a path is allowed.
    Writes are restricted to specific output directories within roots.
    
    Args:
        path: Path to check.
        roots: List of allowed roots.
        
    Returns:
        True if write is allowed, False otherwise.
    """
    if not is_path_allowed(path, roots):
        return False
        
    # TODO: Implement more granular write restrictions per spec
    # For now, allow writes if within roots (MVP)
    # In future: restrict to specs/ and templates/ output dirs
    return True
