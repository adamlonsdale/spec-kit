import pytest
from specify_cli.mcp.tools import specs
from specify_cli.mcp import catalog, roots
from pathlib import Path
from unittest.mock import MagicMock, patch

@pytest.fixture
def mock_roots():
    with patch('specify_cli.mcp.roots.get_roots') as mock:
        yield mock

@pytest.fixture
def mock_catalog():
    with patch('specify_cli.mcp.catalog.scan_specs') as mock:
        yield mock

def test_list_specs_empty(mock_roots, mock_catalog):
    """Test list_specs when no specs exist."""
    mock_roots.return_value = [Path("/tmp")]
    mock_catalog.return_value = []
    
    result = specs.list_specs(None)
    assert result == "No specifications found."

def test_list_specs_found(mock_roots, mock_catalog):
    """Test list_specs when specs exist."""
    mock_roots.return_value = [Path("/tmp")]
    mock_catalog.return_value = [
        catalog.SpecEntry(id="spec-1", title="Spec One", path=Path("/tmp/spec1.md"), category="feature")
    ]
    
    result = specs.list_specs(None)
    assert "Available Specifications:" in result
    assert "Spec One" in result
    assert "spec-1" in result

def test_get_spec_found(mock_roots):
    """Test get_spec when spec exists."""
    mock_roots.return_value = [Path("/tmp")]
    
    with patch('specify_cli.mcp.catalog.get_spec_content') as mock_get:
        mock_get.return_value = "# Spec Content"
        result = specs.get_spec("spec-1", None)
        assert result == "# Spec Content"

def test_get_spec_not_found(mock_roots):
    """Test get_spec when spec does not exist."""
    mock_roots.return_value = [Path("/tmp")]
    
    with patch('specify_cli.mcp.catalog.get_spec_content') as mock_get:
        mock_get.return_value = None
        result = specs.get_spec("unknown", None)
        assert "Error: Specification 'unknown' not found" in result
