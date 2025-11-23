# Contract: MCP Server CLI

**Command**: `specify mcp serve`

## Purpose
Starts the Spec Kit MCP server over stdio, allowing MCP clients to connect and interact with specifications.

## Arguments
None.

## Options
- `--verbose` / `-v`: Enable verbose logging (default: False).
- `--json-logs`: Output logs in JSON format to stderr (default: False).

## Environment Variables
- `SPECIFY_MCP_LOG_LEVEL`: Set log level (DEBUG, INFO, WARNING, ERROR). Overrides `--verbose`.

## Input/Output
- **Stdin/Stdout**: Used exclusively for MCP JSON-RPC protocol messages.
- **Stderr**: Used for logging and diagnostics.

## Behavior
1. **Startup**:
   - Validates environment and dependencies.
   - Initializes MCP server instance.
   - Starts listening on stdio.
2. **Shutdown**:
   - Gracefully shuts down on SIGINT/SIGTERM or stdin closure.
3. **Errors**:
   - Startup failures (e.g., missing dependencies) exit with non-zero status code and error message to stderr.

## Observability
- **Logs**:
  - Written to stderr.
  - Format: Text (default) or JSON (`--json-logs`).
  - Levels: INFO (default), DEBUG (`--verbose`).
- **Metrics**:
  - None currently exposed.
- **Tracing**:
  - Not implemented.
