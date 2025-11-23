import pytest
from specify_cli.mcp.tools import specs
from specify_cli.mcp import roots
from pathlib import Path
import tempfile

def test_access_outside_root():
    """Test that accessing files outside root is denied (or returns not found safely)."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        # Create a file outside the "project root"
        outside_file = root / "secret.txt"
        outside_file.write_text("secret", encoding="utf-8")
        
        project_root = root / "project"
        project_root.mkdir()
        
        # Mock roots to be only project_root
        with pytest.MonkeyPatch.context() as m:
            m.setattr(roots, "get_roots", lambda: [project_root])
            
            # Try to access the outside file via relative path traversal
            # Note: The current implementation of get_spec uses catalog scanning, 
            # so it doesn't take arbitrary paths, but IDs. 
            # If we had a tool that took paths, we'd test traversal here.
            # For get_spec, we test that an ID that doesn't exist in catalog returns error.
            
            result = specs.get_spec("../secret.txt", None)
            assert "Error" in result or "not found" in result
            assert result != "secret"

def test_malformed_spec_handling():
    """Test handling of malformed spec files."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        specs_dir = root / "specs"
        specs_dir.mkdir()
        
        # Create a spec that isn't readable or is empty
        bad_spec = specs_dir / "bad-spec"
        bad_spec.mkdir()
        (bad_spec / "spec.md").touch() # Empty file
        
        with pytest.MonkeyPatch.context() as m:
            m.setattr(roots, "get_roots", lambda: [root])
            
            # Should not crash
            result = specs.list_specs(None)
            assert "bad-spec" in result # It might list it, but title might be ID
            
            content = specs.get_spec("bad-spec", None)
            assert content == "" # Empty content
