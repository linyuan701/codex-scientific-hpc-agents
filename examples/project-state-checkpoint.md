# Material project-state checkpoint

The historian runs only when Main issues a checkpoint contract for a stable change that future work must inherit.

## Checkpoint test

1. Would future work risk being incorrect if this fact were forgotten?
2. Is the fact sufficiently validated or frozen to be canonical?
3. Does it change current state, a contract, blocker, gate, artifact, or next allowed action?

If any answer is no, return `NO_CHECKPOINT_NEEDED`. If the evidence conflicts or authority is missing, return `NEEDS_MAIN_DECISION`.

## Contract example

```text
Checkpoint identity: <CHECKPOINT_ID>
Validated state change: <MATERIAL_CHANGE>
Evidence: <EVIDENCE_REFERENCE>
Allowed files:
  - docs/PROJECT_STATE.md
  - docs/DECISION_LOG.md
  - manifests/RUN_LEDGER.tsv
Required updates: <EXACT_SECTIONS_OR_ROWS>
Unresolved items to retain: <ITEMS>
```

The historian never edits the phase plan, agent configuration, scientific code, or batch manifests and never commits, pushes, uses SSH, or submits jobs.
