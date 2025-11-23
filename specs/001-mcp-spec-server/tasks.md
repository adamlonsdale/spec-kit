---

description: "Task list for implementation of the MCP server feature"

---

# Tasks: Model Context Protocol Server for Spec Kit

**Input**: Design documents from `/specs/001-mcp-spec-server/`  
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Tests are mandatory per the constitution. Contract and integration coverage must be written first and fail before implementation; add unit tests where they add clarity or speed.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- Single project: `src/`, `tests/` at repository root

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Ensure environment, dependencies, and structure are ready.

- [ ] T001 Verify Python 3.11+ toolchain and virtualenv for project (repository root)
- [ ] T002 Add MCP server dependency placeholder to `pyproject.toml` (project deps section)
- [ ] T003 [P] Ensure `src/specify_cli/mcp/` module namespace exists with `__init__.py`
- [ ] T004 [P] Create baseline test directories `tests/contract/mcp/`, `tests/integration/mcp/`, `tests/unit/mcp/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core scaffolding and contracts that all stories rely on. ⚠️ No user story work until complete.

- [ ] T005 Define MCP server CLI contract doc at `specs/001-mcp-spec-server/contracts/mcp-server-cli.md` (update if gaps found)
- [ ] T006 Implement CLI command stub `specify mcp serve` in `src/specify_cli/cli/mcp.py` and wire into Typer app
- [ ] T007 [P] Configure logging defaults (text + `--json-logs`) in `src/specify_cli/mcp/logging.py`
- [ ] T008 [P] Establish root resolution and allow-write policy utilities in `src/specify_cli/mcp/roots.py` per spec/scoped writes
- [ ] T009 Create MCP server bootstrap scaffold with stdio transport in `src/specify_cli/mcp/server.py` (no business logic yet)
- [ ] T010 Contract test scaffold for CLI startup and invalid configs in `tests/contract/mcp/test_cli_contract.py`

---

## Phase 3: User Story 1 - Universal spec access (Priority: P1) 🎯 MVP

**Goal**: MCP clients can list and fetch specs via MCP tools.

**Independent Test**: Start server, `list-specs`, then `get-spec` returns full text for selected id.

### Tests for User Story 1 (write first)

- [ ] T011 [P] [US1] Contract tests for `list-specs`/`get-spec` MCP tools in `tests/contract/mcp/test_specs_contract.py`
- [ ] T012 [P] [US1] Integration test for list→get flow using sample specs in `tests/integration/mcp/test_specs_flow.py`

### Implementation for User Story 1

- [ ] T013 [P] [US1] Implement spec catalog discovery in `src/specify_cli/mcp/catalog.py` (walk roots, build ids/titles/paths)
- [ ] T014 [P] [US1] Implement `list-specs` MCP tool registration in `src/specify_cli/mcp/tools/specs.py`
- [ ] T015 [P] [US1] Implement `get-spec` MCP tool to return full content in `src/specify_cli/mcp/tools/specs.py`
- [ ] T016 [US1] Wire catalog and tools into server bootstrap in `src/specify_cli/mcp/server.py`
- [ ] T017 [US1] Update quickstart with US1 validation steps in `specs/001-mcp-spec-server/quickstart.md`

**Checkpoint**: US1 independently testable (list + get specs).

---

## Phase 4: User Story 2 - Access to tools, resources, and prompts (Priority: P2)

**Goal**: Clients can discover and retrieve workflow assets (templates/rules/checklists) and prompts.

**Independent Test**: `list-resources` and `get-resource` return assets; `list-prompts` and `get-prompt` return rendered guidance without agent-specific syntax.

### Tests for User Story 2 (write first)

- [ ] T018 [P] [US2] Contract tests for resources/prompts listing and retrieval in `tests/contract/mcp/test_resources_prompts_contract.py`
- [ ] T019 [P] [US2] Integration test for fetching template + prompt in `tests/integration/mcp/test_resources_prompts_flow.py`

### Implementation for User Story 2

- [ ] T020 [P] [US2] Implement resource catalog (templates/rules/checklists) in `src/specify_cli/mcp/resources.py`
- [ ] T021 [P] [US2] Implement `list-resources` and `get-resource` tools in `src/specify_cli/mcp/tools/resources.py`
- [ ] T022 [P] [US2] Define prompt definitions/templates in `src/specify_cli/mcp/prompts.py`
- [ ] T023 [P] [US2] Implement `list-prompts` and `get-prompt` tools in `src/specify_cli/mcp/tools/prompts.py`
- [ ] T024 [US2] Ensure responses include metadata per contract (name, description, intended_use, placeholders) in `src/specify_cli/mcp/tools/prompts.py`
- [ ] T025 [US2] Document US2 quickstart usage in `specs/001-mcp-spec-server/quickstart.md`

**Checkpoint**: US1 and US2 independently testable (specs + assets/prompts).

---

## Phase 5: User Story 3 - Elicitation and sampling support (Priority: P3)

**Goal**: Server returns elicitation questions for missing inputs and requires confirmation for sampling-sensitive actions.

**Independent Test**: Incomplete request yields `status=needs_input`; providing answers lets tool complete. Write-capable action prompts confirmation before proceeding.

### Tests for User Story 3 (write first)

- [ ] T026 [P] [US3] Contract tests for elicitation responses and sampling confirmations in `tests/contract/mcp/test_elicitation_sampling_contract.py`
- [ ] T027 [P] [US3] Integration test for incomplete request → elicitation → completion in `tests/integration/mcp/test_elicitation_flow.py`

### Implementation for User Story 3

- [ ] T028 [P] [US3] Implement elicitation pack generation/utilities in `src/specify_cli/mcp/elicitation.py`
- [ ] T029 [P] [US3] Integrate elicitation responses in tools (`get-prompt`, future write-capable) in `src/specify_cli/mcp/tools/prompts.py`
- [ ] T030 [P] [US3] Implement sampling rule handling and confirmation gating in `src/specify_cli/mcp/sampling.py`
- [ ] T031 [US3] Enforce write confirmation flow in server/tool dispatcher in `src/specify_cli/mcp/server.py`
- [ ] T032 [US3] Update quickstart with elicitation and sampling behavior in `specs/001-mcp-spec-server/quickstart.md`

**Checkpoint**: All three user stories independently testable.

---

## Phase 6: Polish & Cross-Cutting Concerns

- [ ] T033 [P] Add observability details (structured logs examples) to `specs/001-mcp-spec-server/contracts/mcp-server-cli.md`
- [ ] T034 [P] Add negative/edge-case integration tests (missing roots, disallowed writes) in `tests/integration/mcp/test_edge_cases.py`
- [ ] T035 Security review of root traversal and path validation logic in `src/specify_cli/mcp/roots.py`
- [ ] T036 [P] Consolidate docs updates (plan/research if needed) to reflect final interfaces in `specs/001-mcp-spec-server/`
- [ ] T037 Run quickstart validation end-to-end and record notes in `specs/001-mcp-spec-server/quickstart.md`

---

## Dependencies & Execution Order

- Setup (Phase 1) → Foundational (Phase 2) → US1 (Phase 3) → US2 (Phase 4) → US3 (Phase 5) → Polish (Phase 6).
- Story dependencies: US1 is MVP; US2 depends on foundational and can reuse catalog utilities; US3 depends on foundational and tool structures, but should not break US1/US2 flows.
- Within stories: tests before implementation; models/catalog before tools; tools before server wiring where applicable.

## Parallel Opportunities

- Phase 1 tasks T003–T004 can run in parallel after environment check.
- Phase 2 tasks T007 and T008 parallel; T006/T009 depend on plan structure; T010 can start after T006 skeleton exists.
- Story tests marked [P] can be authored in parallel; resource and prompt tooling (T020–T023) can proceed in parallel after catalogs are defined.
- Elicitation (T028–T030) can proceed in parallel, then wired via T031.

## Implementation Strategy

- MVP = Complete US1 after Setup + Foundational; demo list/get specs via MCP.
- Incremental delivery: US2 adds resources/prompts; US3 adds elicitation/sampling safeguards; Polish finalizes hardening and docs.

