import asyncio
import sys
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server
mcp = FastMCP("spec-kit-mcp")

# Import tools to register them
from specify_cli.mcp.tools import specs, resources, prompts

def serve():
    """
    Start the MCP server.
    """
    # This is a blocking call that runs the server over stdio
    mcp.run(transport="stdio")

if __name__ == "__main__":
    serve()
