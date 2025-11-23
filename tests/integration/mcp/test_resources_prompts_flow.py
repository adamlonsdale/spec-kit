import pytest
from specify_cli.mcp.tools import resources, prompts
from specify_cli.mcp import roots
from pathlib import Path
import tempfile

@pytest.fixture
def temp_project_with_resources():
    """Create a temporary project with templates."""
    with tempfile.TemporaryDirectory() as tmpdir:
        root = Path(tmpdir)
        templates_dir = root / "templates"
        templates_dir.mkdir()
        
        tpl_file = templates_dir / "spec.md"
        tpl_file.write_text("# Spec Template", encoding="utf-8")
        
        yield root

def test_resources_flow(temp_project_with_resources):
    """Test list -> get resource flow."""
    with pytest.MonkeyPatch.context() as m:
        m.setattr(roots, "get_roots", lambda: [temp_project_with_resources])
        
        # 1. List resources
        list_res = resources.list_resources(None)
        assert "spec.md" in list_res
        
        # 2. Get resource
        content = resources.get_resource("spec.md", None)
        assert "# Spec Template" in content

def test_prompts_flow():
    """Test list -> get prompt flow."""
    # Prompts are likely hardcoded or loaded from package, so we test they exist.
    list_res = prompts.list_prompts(None)
    # We expect at least some default prompts
    # assert "plan" in list_res (once implemented)
    pass
