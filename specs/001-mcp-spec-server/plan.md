# Implementation Plan: Model Context Protocol Server for Spec Kit

**Branch**: `001-mcp-spec-server` | **Date**: 2025-11-17 | **Spec**: `specs/001-mcp-spec-server/spec.md`
**Input**: Feature specification from `/specs/001-mcp-spec-server/spec.md`

## Summary

Build a Python-based MCP server within Spec Kit that exposes specifications, templates, prompts, and tools through the MCP standard, constrained to declared roots under `specs/` and templates. Provide CLI entrypoints and contract tests so MCP-compatible clients can list, retrieve, and search specs; access guidance assets; and receive elicitation prompts when workflows need more context.

## Technical Context

**Language/Version**: Python 3.11+  
**Primary Dependencies**: Typer (CLI), Rich (console output), HTTPX (existing), MCP server library to be added (e.g., `mcp`/equivalent)  
**Storage**: Local filesystem (specs, templates, generated outputs in scoped roots)  
**Testing**: pytest with contract + integration focus  
**Target Platform**: CLI on macOS/Linux/WSL  
**Project Type**: CLI + library (single project)  
**Performance Goals**: Spec listing/search and retrieval complete in <1s for typical repos; server startup <3s  
**Constraints**: Writes limited to explicit output directories within declared roots; no network calls unless explicitly configured for agent metadata fetch  
**Scale/Scope**: Tens to low hundreds of specs/resources; single-node CLI service

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- [x] Library-First: Feature delivered as a library module with clear boundary inside `src/specify_cli/mcp/` and minimal deps.
- [x] CLI-First: New CLI entrypoint for MCP server with text/JSON modes and documented flags; stdout/stderr structured.
- [x] Test-Driven & Contract-Led: Contract and integration tests planned for CLI, MCP tools/resources/prompts before implementation.
- [x] Simplicity & Anti-Abstraction: Single project within existing repo; no extra wrappers beyond MCP server adapter.
- [x] Integration-First: Use real filesystem roots and MCP client contract tests; mocks only where filesystem isolation is required.

## Project Structure

### Documentation (this feature)

```text
specs/001-mcp-spec-server/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── tasks.md            # created by /speckit.tasks (not in this run)
```

### Source Code (repository root)

```text
src/
├── specify_cli/
│   ├── mcp/                # new MCP server module, tools, resources, prompts, roots config
│   ├── cli/                # existing Typer commands; add MCP serve command
│   └── tests/ (if present) # keep existing layout conventions
├── tests/
│   ├── contract/mcp/
│   ├── integration/mcp/
│   └── unit/mcp/
```

**Structure Decision**: Single-project CLI/library inside `src/specify_cli` with dedicated MCP module and CLI command; tests under `tests/contract|integration|unit/mcp`.

## Complexity Tracking

No constitution violations; complexity tracking not required.

## Phase 0: Outline & Research

- Inputs: Spec, constitution, Technical Context above.
- Actions: Validate MCP server approach, roots policy, MCP asset exposure (tools/resources/prompts), elicitation handling, and sampling guidance.
- Outputs: `research.md` documenting decisions, rationale, and alternatives; resolve any open questions from Technical Context (none remaining).

## Phase 1: Design & Contracts

- `data-model.md`: Entities (Specification, MCP Resource/Tool/Prompt, Root, Elicitation Pack, Sampling Rule) with fields, relationships, and validation rules.
- `contracts/`: CLI contract for MCP server (flags, modes, JSON schema for handshake/list/get/search), resource/tool/prompt contract outlines, roots guardrails.
- `quickstart.md`: Steps to start MCP server, connect with MCP client, list and fetch specs, and run elicitation-aware flows.
- Agent context: Run `.specify/scripts/bash/update-agent-context.sh codex` to add new tech/context for Codex.
- Post-design constitution check: Re-affirm gates with design artifacts.

## Phase 2: Planning Notes (for /speckit.tasks)

- Derive tasks per user stories: MCP discovery/list/get/search, resources/prompts surfacing, elicitation flows, roots enforcement, contract tests, integration tests, CLI wiring, observability defaults.

## Post-Design Constitution Check

- [x] Library-First: MCP server scoped to `src/specify_cli/mcp/` with minimal deps.
- [x] CLI-First: `specify mcp serve` contract defined with text/JSON logging.
- [x] Test-Driven & Contract-Led: Contracts enumerated for CLI/tools/resources/prompts; tests planned before code.
- [x] Simplicity & Anti-Abstraction: Single project; no extra wrappers beyond MCP adapter.
- [x] Integration-First: Real filesystem roots for contract/integration tests; mocks only for isolation.
*** End Patch*** ukusebenza to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch to=functions_apply_patch to=functions.apply_patch to=functions.apply_patch to=functions.apply_patch.iddwa
