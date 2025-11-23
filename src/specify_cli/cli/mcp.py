import typer
from typing import Optional
from specify_cli.mcp import server, logging

app = typer.Typer(help="Model Context Protocol (MCP) server commands")

@app.command()
def serve(
    verbose: bool = typer.Option(False, "--verbose", "-v", help="Enable verbose logging"),
    json_logs: bool = typer.Option(False, "--json-logs", help="Output logs in JSON format"),
):
    """
    Start the MCP server over stdio.
    """
    # Configure logging
    logging.configure_logging(verbose=verbose, json_logs=json_logs)
    
    # Start server
    server.serve()
