from mcp.server.fastmcp import Context
from specify_cli.mcp.server import mcp
from specify_cli.mcp import catalog, roots

@mcp.tool()
def list_specs(ctx: Context) -> str:
    """
    List available specifications in the project.
    Returns a formatted list of specs with IDs and titles.
    """
    # Get allowed roots (currently just CWD)
    project_roots = roots.get_roots()
    
    specs = catalog.scan_specs(project_roots)
    
    if not specs:
        return "No specifications found."
        
    output = ["Available Specifications:"]
    for spec in specs:
        output.append(f"- **{spec.title}** (ID: `{spec.id}`)")
        
    return "\n".join(output)

@mcp.tool()
def get_spec(spec_id: str, ctx: Context) -> str:
    """
    Get the full content of a specification by its ID.
    
    Args:
        spec_id: The identifier of the spec (e.g., '001-mcp-spec-server').
    """
    project_roots = roots.get_roots()
    content = catalog.get_spec_content(project_roots, spec_id)
    
    if content is None:
        # TODO: Return proper error
        return f"Error: Specification '{spec_id}' not found."
        
    return content
