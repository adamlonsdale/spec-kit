<!--
Sync Impact Report
- Version: N/A -> 1.0.0
- Modified principles: Established initial set (Library-First Modularization; CLI-First Text I/O & Observability; Test-Driven & Contract-Led Development; Simplicity & Anti-Abstraction Guardrails; Integration-First Reliability)
- Added sections: Specification-Driven Workflow Constraints; Development Workflow & Quality Gates
- Removed sections: None
- Templates requiring updates: ✅ templates/plan-template.md; ✅ templates/tasks-template.md; ✅ templates/commands/tasks.md
- TODOs: None
-->

# Spec Kit Constitution

## Core Principles

### I. Library-First Modularization
Every feature MUST begin as a standalone library with a clear boundary, owner, and semantic versioning.
Application layers only orchestrate and wire libraries together; business logic lives inside libraries.
Cross-library dependencies MUST be minimal, acyclic, and explicitly justified in the plan.
Rationale: Forces modularity, reusability, and parallelizable development.

### II. CLI-First Text I/O & Observability
Every library MUST expose a CLI entrypoint that accepts text via stdin/args/files and emits text to
stdout/stderr with a JSON option for structured exchange. Default logging MUST be structured and
routed to stdout/stderr with error paths clearly separated. CLI contracts and flags MUST be recorded
in the implementation plan and quickstart to keep tools testable and inspectable.

### III. Test-Driven & Contract-Led Development (NON-NEGOTIABLE)
No implementation code is written before tests exist, are user-approved, and fail. Contract tests for
all external and inter-library interfaces MUST precede implementation, followed by integration and
targeted unit tests. Quickstart scenarios MUST be executable to prove behavior end-to-end. Tests are
part of the deliverable, not optional; failing tests gate merges until satisfied.

### IV. Simplicity & Anti-Abstraction Guardrails
Initial implementations MUST run with ≤3 projects. Any additional project/package, abstraction, or
wrapper requires documented justification in the plan’s Complexity Tracking. Prefer direct framework
features over custom wrappers; avoid speculative extensibility and unused indirection. Choose the
simplest design that satisfies the requirements today.

### V. Integration-First Reliability
Integration and contract tests take precedence over isolated unit mocks. Prefer real dependencies and
services in tests (databases, queues, external APIs) unless a mock is explicitly justified. Define
contract tests for every interface before implementation and keep them executable in CI. Quickstart
flows MUST validate live paths, observability hooks, and error handling.

## Specification-Driven Workflow Constraints
Specifications, plans, and tasks are the single source of truth. No implementation may start without
an approved feature spec, implementation plan, and task list that reflect the active principles.
Every ambiguity is marked as `NEEDS CLARIFICATION` and resolved through research before design is
finalized. Plans MUST declare library boundaries, CLI commands, test strategy (contract/integration
first), dependencies, and complexity justifications. Regeneration of code MUST follow regeneration of
specs/plans/tasks to preserve alignment.

## Development Workflow & Quality Gates
Phase -1: Constitution Check — fail fast on principle violations (library-first, CLI-first, TDD,
simplicity caps, integration-first). Phase 0: Research resolves all `NEEDS CLARIFICATION`. Phase 1:
Design produces data models, contracts, and quickstart scenarios anchored to the principles. Phase 2:
Tasks enumerate TDD-first work per user story with explicit file paths. Implementation phases MUST
run tests before code changes, prioritize integration/contract coverage, and keep quickstart runnable
after every increment. Each PR includes a constitution compliance note and updates artifacts when
principles affect scope.

## Governance
The constitution supersedes all other practices; non-compliance is a merge blocker. Amendments require
maintainer approval with documented rationale, migration plan, and updates to dependent templates and
guides. Versioning follows semantic rules: MAJOR for breaking/removing principles, MINOR for new or
materially expanded principles/sections, PATCH for clarifications. Every amendment updates
`memory/constitution.md`, templates, and release notes, and records the amended date. Compliance
reviews occur at plan creation, before tasks generation, and in every PR review.

**Version**: 1.0.0 | **Ratified**: 2025-11-17 | **Last Amended**: 2025-11-17
