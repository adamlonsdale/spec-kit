from mcp.server.fastmcp import Context
from specify_cli.mcp.server import mcp
from specify_cli.mcp import resources, roots

@mcp.tool()
def list_resources(ctx: Context) -> str:
    """
    List available resources (templates, checklists).
    """
    project_roots = roots.get_roots()
    res_list = resources.scan_resources(project_roots)
    
    if not res_list:
        return "No resources found."
        
    output = ["Available Resources:"]
    for res in res_list:
        output.append(f"- **{res.name}** (ID: `{res.id}`): {res.description}")
        
    return "\n".join(output)

@mcp.tool()
def get_resource(resource_id: str, ctx: Context) -> str:
    """
    Get the content of a resource (template) by its ID.
    
    Args:
        resource_id: The identifier of the resource (e.g., 'spec.md').
    """
    project_roots = roots.get_roots()
    content = resources.get_resource_content(project_roots, resource_id)
    
    if content is None:
        return f"Error: Resource '{resource_id}' not found."
        
    return content
