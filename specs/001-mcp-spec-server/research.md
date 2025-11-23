# Research: Model Context Protocol Server for Spec Kit

**Branch**: `001-mcp-spec-server` | **Date**: 2025-11-17  
**Purpose**: Resolve open design questions and record rationale before design/contracts.

## Decisions

### 1) MCP transport and runtime model
- **Decision**: Implement MCP server as a Python library module with a CLI entrypoint that serves over stdio (MCP-compliant stream) for compatibility with MCP clients.
- **Rationale**: Stdio transport is the common denominator for MCP clients and aligns with CLI-first. Keeps deployment simple and avoids network exposure by default.
- **Alternatives considered**: WebSocket server (higher surface area, extra deps), HTTP/REST façade (not MCP-native), embedding inside agent-specific adapters (reintroduces coupling).

### 2) Roots and write policy
- **Decision**: Roots limited to `specs/` plus template/rules directories; writes allowed only to explicit output subdirectories (e.g., the active feature folder) inside those roots.
- **Rationale**: Minimizes blast radius while supporting artifact generation and updates tied to the active feature.
- **Alternatives considered**: Read-only roots (blocks needed outputs), broad write access across repo (higher risk of unintended edits).

### 3) MCP assets coverage (tools/resources/prompts)
- **Decision**: Expose tools for list/get/search specs; resources for templates/rules/checklists; prompts guiding spec/plan/clarify flows; include metadata (descriptions, inputs/outputs) per MCP spec.
- **Rationale**: Maps directly to spec requirements and ensures agents can follow Spec-Driven Development without agent-specific commands.
- **Alternatives considered**: Limit to specs-only (insufficient guidance), expose plan/task editing tools (premature; handled in separate flows).

### 4) Elicitation and sampling behavior
- **Decision**: When required inputs are missing, return structured elicitation prompts (questions + expected fields). Sampling defaults to conservative mode: require confirmation before actions that would write artifacts.
- **Rationale**: Ensures workflows do not stall and keeps users in control of write operations.
- **Alternatives considered**: Implicit defaults (risk incorrect assumptions), hard-fail on missing inputs (worse UX).

### 5) Testing approach
- **Decision**: Contract tests for CLI/MCP handshake, list/get/search behavior, roots enforcement, and elicitation responses; integration tests using temp roots with sample specs/assets.
- **Rationale**: Aligns with constitution (contract-led, integration-first) and validates real filesystem behavior.
- **Alternatives considered**: Unit-only tests (insufficient coverage), heavy mocking of filesystem (misses root enforcement).

## Resolved Unknowns

All technical context items have concrete decisions; no remaining `NEEDS CLARIFICATION` markers.
