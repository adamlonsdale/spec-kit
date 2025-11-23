import os
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass

@dataclass
class SpecEntry:
    id: str
    title: str
    path: Path
    category: str

def scan_specs(roots: List[Path]) -> List[SpecEntry]:
    """
    Scan roots for specifications.
    Assumes specs are markdown files in a `specs/` directory or similar structure.
    
    For Spec Kit, we look for `specs/` directory in the roots.
    Inside `specs/`, we look for subdirectories (features) containing `spec.md`.
    """
    entries = []
    
    for root in roots:
        specs_dir = root / "specs"
        if not specs_dir.exists():
            continue
            
        # Walk immediate subdirectories of specs/
        for item in specs_dir.iterdir():
            if item.is_dir():
                spec_file = item / "spec.md"
                if spec_file.exists():
                    # Found a spec
                    spec_id = item.name
                    title = _extract_title(spec_file) or spec_id
                    entries.append(SpecEntry(
                        id=spec_id,
                        title=title,
                        path=spec_file,
                        category="feature"
                    ))
                    
    return entries

def get_spec_content(roots: List[Path], spec_id: str) -> Optional[str]:
    """
    Retrieve content of a spec by ID.
    """
    entries = scan_specs(roots)
    for entry in entries:
        if entry.id == spec_id:
            return entry.path.read_text(encoding="utf-8")
    return None

def _extract_title(path: Path) -> Optional[str]:
    """
    Extract the first H1 header from a markdown file.
    """
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                if line.startswith("# "):
                    return line[2:].strip()
    except Exception:
        pass
    return None
