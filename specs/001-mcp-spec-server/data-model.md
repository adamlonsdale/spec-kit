# Data Model: Model Context Protocol Server for Spec Kit

**Branch**: `001-mcp-spec-server` | **Date**: 2025-11-17

## Entities

### Specification
- **Fields**: `id` (string: branch-number-short-name), `title` (string), `path` (absolute path within roots), `summary` (string), `updated_at` (timestamp), `type` (enum: spec/plan/tasks/research/data-model/quickstart).
- **Relationships**: Belongs to a root; linked to prompts/resources that reference it.
- **Validation**: Path must reside inside allowed roots; file must be readable; `id` unique across catalog.

### MCP Tool
- **Fields**: `name` (string), `description` (string), `inputs` (schema for parameters), `outputs` (schema), `handler` (callable reference), `category` (e.g., list, get, search).
- **Relationships**: Operates on Specifications and Roots.
- **Validation**: Inputs/outputs documented per MCP spec; tool name unique.

### MCP Resource
- **Fields**: `name`, `description`, `path` (within roots), `type` (template/rules/checklist/asset), `read_only` (bool).
- **Relationships**: Belongs to a Root; may be referenced by Prompts.
- **Validation**: Must be inside roots; read_only true for templates/rules.

### MCP Prompt
- **Fields**: `name`, `description`, `content` (template), `intended_use` (spec/plan/clarify), `placeholders` (list).
- **Relationships**: References Specifications/Resources; may emit Elicitation Packs.
- **Validation**: No unresolved placeholders when served; name unique.

### Root
- **Fields**: `name`, `path`, `allowed_writes` (list of subdirectories), `read_only` (bool).
- **Relationships**: Scopes Specifications, Resources, Tools.
- **Validation**: Paths must exist; writes confined to `allowed_writes`; deny traversal outside root.

### Elicitation Pack
- **Fields**: `trigger` (tool/prompt name), `questions` (list of {id, text, expected_type}), `required` (bool per question).
- **Relationships**: Returned by Tools/Prompts when inputs missing.
- **Validation**: All required questions must be answered before proceeding; questions map to tool input fields.

### Sampling Rule
- **Fields**: `action` (e.g., write artifact), `requires_confirmation` (bool), `default_behavior` (proceed/ask/cancel), `notes` (string).
- **Relationships**: Bound to Tools/Prompts that perform write operations.
- **Validation**: Confirmation enforced when `requires_confirmation` is true.

## Derived/Computed Data
- Catalog indexes for specs and resources (by name/path) to speed list/search.
- Search index built from spec titles and summaries (in-memory).

## State & Lifecycle
- Specs/resources discovered at server startup; refreshed on demand or at client request.
- Elicitation Packs generated dynamically per request when inputs missing.
- Sampling Rules evaluated at action time; confirmation requested before writes.

## Data Volumes & Constraints
- Expected catalog size: tens to low hundreds of items; fits in memory.
- File reads/writes scoped to roots; no external network storage.
