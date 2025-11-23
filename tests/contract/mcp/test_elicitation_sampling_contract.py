import pytest
from specify_cli.mcp import elicitation, sampling
from unittest.mock import MagicMock

def test_create_elicitation_request():
    """Test creating an elicitation request."""
    request = elicitation.create_request(
        context="Missing feature name",
        questions=[
            elicitation.Question(id="feature_name", text="What is the feature name?")
        ]
    )
    assert request.status == "needs_input"
    assert len(request.questions) == 1
    assert request.questions[0].id == "feature_name"

def test_sampling_confirmation():
    """Test sampling confirmation logic."""
    # This is a placeholder for sampling logic which might involve MCP sampling protocol
    # For now, we test a helper that checks if confirmation is needed
    assert sampling.needs_confirmation("write_file") is True
    assert sampling.needs_confirmation("read_file") is False
