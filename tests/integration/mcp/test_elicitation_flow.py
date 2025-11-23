import pytest
from specify_cli.mcp import elicitation
from specify_cli.mcp.tools import prompts
from unittest.mock import patch

def test_elicitation_flow():
    """
    Test a flow where a tool returns an elicitation request.
    """
    # We'll mock a tool that uses elicitation
    with patch('specify_cli.mcp.prompts.get_prompt') as mock_get:
        # Simulate missing arg
        mock_get.side_effect = elicitation.ElicitationRequired(
            "Missing args", 
            [elicitation.Question("arg1", "Value for arg1?")]
        )
        
        try:
            prompts.get_prompt("test-prompt", None, "{}")
        except elicitation.ElicitationRequired as e:
            assert e.questions[0].id == "arg1"
