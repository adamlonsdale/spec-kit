import pytest
from specify_cli.mcp.tools import specs
from specify_cli.mcp import catalog, roots
from pathlib import Path
import tempfile
import shutil

@pytest.fixture
def temp_project():
    """Create a temporary project with specs."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        specs_dir = root / "specs"
        specs_dir.mkdir()
        
        # Create a sample spec
        spec1_dir = specs_dir / "001-feature"
        spec1_dir.mkdir()
        spec1_file = spec1_dir / "spec.md"
        spec1_file.write_text("# Feature One\n\nDescription here.", encoding="utf-8")
        
        yield root

def test_specs_flow_integration(temp_project):
    """
    Test the flow: list specs -> pick one -> get content.
    Using real file system operations in temp dir.
    """
    # Mock roots to point to temp_project
    with pytest.MonkeyPatch.context() as m:
        m.setattr(roots, "get_roots", lambda: [temp_project])
        
        # 1. List specs
        list_result = specs.list_specs(None)
        assert "Feature One" in list_result
        assert "001-feature" in list_result
        
        # 2. Get spec content
        content = specs.get_spec("001-feature", None)
        assert "# Feature One" in content
        assert "Description here." in content
        
        # 3. Get unknown spec
        error = specs.get_spec("unknown", None)
        assert "Error: Specification 'unknown' not found" in error
