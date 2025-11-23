import pytest
from typer.testing import CliRunner
from specify_cli import app

runner = CliRunner()

def test_mcp_serve_help():
    """Test that 'specify mcp serve --help' works."""
    result = runner.invoke(app, ["mcp", "serve", "--help"])
    assert result.exit_code == 0
    assert "Start the MCP server" in result.stdout

def test_mcp_serve_invalid_option():
    """Test that invalid options cause failure."""
    result = runner.invoke(app, ["mcp", "serve", "--invalid"])
    assert result.exit_code != 0
