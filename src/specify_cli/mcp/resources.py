import os
from pathlib import Path
from typing import List, Optional
from dataclasses import dataclass

@dataclass
class ResourceEntry:
    id: str
    name: str
    path: Path
    description: str

def scan_resources(roots: List[Path]) -> List[ResourceEntry]:
    """
    Scan roots for resources (templates, checklists).
    """
    entries = []
    
    for root in roots:
        templates_dir = root / "templates"
        if not templates_dir.exists():
            continue
            
        for item in templates_dir.iterdir():
            if item.is_file() and item.suffix == ".md":
                entries.append(ResourceEntry(
                    id=item.name,
                    name=item.stem.replace("-", " ").title(),
                    path=item,
                    description=f"Template: {item.name}"
                ))
                
    return entries

def get_resource_content(roots: List[Path], resource_id: str) -> Optional[str]:
    """
    Retrieve content of a resource by ID.
    """
    entries = scan_resources(roots)
    for entry in entries:
        if entry.id == resource_id:
            return entry.path.read_text(encoding="utf-8")
    return None
