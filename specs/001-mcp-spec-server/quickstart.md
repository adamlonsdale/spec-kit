# Quickstart: MCP Server for Spec Kit

**Branch**: `001-mcp-spec-server`

## Prerequisites
- Python 3.11+
- Install project deps: `pip install -e .`
- Ensure specs exist under `specs/`.

## Start MCP Server (stdio)
```bash
specify mcp serve --root specs --root templates --allow-write specs/001-mcp-spec-server
```
- Logs to stderr (Rich); MCP stream on stdio.
- Add `--json-logs` for machine-readable diagnostics.

## Connect with MCP Client
1) From client, start an MCP session pointing to the stdio command above.  
2) Call `list-specs` to see catalog.  
3) Call `get-spec` with an id (e.g., `001-mcp-spec-server`) to retrieve content.

## Using Tools/Resources/Prompts
- `list-resources` → see templates/rules/checklists.
- `get-resource` → fetch template content.
- `list-prompts` / `get-prompt` → retrieve guidance for spec/plan/clarify flows.
- `search-specs --query "<term>"` → find matching specs.

## Elicitation & Sampling
- If a required input is missing, responses include `status=needs_input` with questions to answer.
- Write-capable actions return `status=confirm` sampling notices; respond per MCP client flow before writes proceed.

## Validation
- **US1 (Specs)**:
  - Run contract tests: `python3 -m pytest tests/contract/mcp/test_specs_contract.py`
  - Run integration tests: `python3 -m pytest tests/integration/mcp/test_specs_flow.py`
  - Manual: Connect an MCP client (e.g. Claude Desktop) and verify `list-specs` shows your specs.
- **US2 (Resources/Prompts)**:
  - Run contract tests: `python3 -m pytest tests/contract/mcp/test_resources_prompts_contract.py`
  - Run integration tests: `python3 -m pytest tests/integration/mcp/test_resources_prompts_flow.py`
  - Manual: Verify `list-resources` and `list-prompts` return items. Try `get-prompt` with `plan-feature`.
- **US3 (Elicitation)**:
  - Run contract tests: `python3 -m pytest tests/contract/mcp/test_elicitation_sampling_contract.py`
  - Run integration tests: `python3 -m pytest tests/integration/mcp/test_elicitation_flow.py`
  - Manual: Call `get-prompt` with `plan-feature` but missing arguments. Verify it returns questions.
