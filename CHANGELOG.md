# Changelog

All notable changes to this package will be documented here.

## Unreleased

### Added

- Static full-package role registry, routing-expectation metadata, configuration audit, and documented delegation runtime-regression scenarios.

### Changed

- Clarified selective single-specialist delegation: avoid unnecessary fan-out without suppressing a clear specialist owner.
- Documented role ownership, compatibility alias handling, and contract-scoped context boundaries without adding a dispatcher or workflow engine.

## 0.2.0 - 2026-08-12

### Added

- Optional `project-historian` role for material canonical-state checkpoints.
- Generic `PROJECT_STATE`, `DECISION_LOG`, `PHASE_PLAN`, and `RUN_LEDGER` templates in the full package.
- Main-owned seven-field phase contracts, dependency-DAG gates, task eligibility, and project-task states.
- Phase-specific batch-manifest pattern with manifest-derived cardinality and optional homogeneous Slurm arrays.
- Examples for phase contracts, checkpoints, and batch manifests.

### Changed

- Clarified that curator gathers read-only evidence while worker owns authorized formal Slurm submission.
- Clarified non-blocking Slurm behavior: at most one immediate status check, with no polling, retry, resubmission, resource/partition changes, or concurrency increase.
- Separated agent parallelism, HPC parallelism, Agent Design work, and scientific workstreams.
- Kept the minimal package state-free while adding Main-owned gate and downstream-continuation rules.

## 1.0.0 - 2026-08-12

### Added

- Minimal main-agent and contract-worker package.
- Full package with read-only SSH/data curator, methodologist, and reviewer.
- Structured `NEEDS_MAIN_DECISION` routing.
- Change-scoped validation and minimal-change guidance.
- Non-blocking Slurm workflow guidance.
- Sanitized runtime permission example with environment placeholders.
- Setup and execution-contract examples.

### Notes

- No scientific project data, conversation logs, credentials, historical job references, or environment-specific permission rules are included.
