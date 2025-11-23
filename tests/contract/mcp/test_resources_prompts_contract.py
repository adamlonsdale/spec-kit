import pytest
from specify_cli.mcp.tools import resources, prompts
from specify_cli.mcp import catalog
from pathlib import Path
from unittest.mock import patch

@pytest.fixture
def mock_roots():
    with patch('specify_cli.mcp.roots.get_roots') as mock:
        yield mock

def test_list_resources_contract(mock_roots):
    """Test list_resources contract."""
    mock_roots.return_value = [Path("/tmp")]
    # Mock resource catalog scan
    with patch('specify_cli.mcp.resources.scan_resources') as mock_scan:
        mock_scan.return_value = []
        result = resources.list_resources(None)
        assert "No resources found" in result

def test_get_resource_contract(mock_roots):
    """Test get_resource contract."""
    mock_roots.return_value = [Path("/tmp")]
    with patch('specify_cli.mcp.resources.get_resource_content') as mock_get:
        mock_get.return_value = "Template Content"
        result = resources.get_resource("tpl-1", None)
        assert result == "Template Content"

def test_list_prompts_contract():
    """Test list_prompts contract."""
    with patch('specify_cli.mcp.prompts.list_prompts') as mock_list:
        mock_list.return_value = []
        result = prompts.list_prompts(None)
        assert "No prompts found" in result

def test_get_prompt_contract():
    """Test get_prompt contract."""
    with patch('specify_cli.mcp.prompts.get_prompt') as mock_get:
        mock_get.return_value = "Prompt Content"
        result = prompts.get_prompt("prompt-1", None)
        assert result == "Prompt Content"
