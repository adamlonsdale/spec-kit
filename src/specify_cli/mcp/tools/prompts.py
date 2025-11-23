from mcp.server.fastmcp import Context
from specify_cli.mcp.server import mcp
from specify_cli.mcp import prompts
import json

@mcp.tool()
def list_prompts(ctx: Context) -> str:
    """
    List available prompts for Spec-Driven Development workflows.
    """
    available_prompts = prompts.list_prompts()
    
    if not available_prompts:
        return "No prompts found."
        
    output = ["Available Prompts:"]
    for p in available_prompts:
        args_str = ", ".join(p.arguments)
        output.append(f"- **{p.name}** (ID: `{p.id}`)")
        output.append(f"  Description: {p.description}")
        output.append(f"  Arguments: {args_str}")
        
    return "\n".join(output)

@mcp.tool()
def get_prompt(prompt_id: str, ctx: Context, arguments_json: str = "{}") -> str:
    """
    Get a rendered prompt by ID with optional arguments.
    
    Args:
        prompt_id: The identifier of the prompt (e.g., 'plan-feature').
        arguments_json: JSON string of arguments to fill the template.
    """
    try:
        args = json.loads(arguments_json)
    except json.JSONDecodeError:
        return "Error: arguments_json must be a valid JSON string."
        
    try:
        content = prompts.get_prompt(prompt_id, args)
    except Exception as e:
        # Check if it's an elicitation requirement (circular import avoidance)
        if hasattr(e, 'request'):
            # Serialize elicitation request to string (or JSON)
            # For MVP, we return a human-readable string that clients might parse
            # In full MCP, this should be a specific protocol message or error code
            req = e.request
            q_str = "\n".join([f"- {q.id}: {q.text}" for q in req.questions])
            return f"STATUS: {req.status}\nCONTEXT: {req.context}\nQUESTIONS:\n{q_str}"
        return f"Error: {str(e)}"
    
    if content is None:
        return f"Error: Prompt '{prompt_id}' not found."
        
    return content
