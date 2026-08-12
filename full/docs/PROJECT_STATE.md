# Project state

This file stores compact current truth, not history or a conversation transcript. Update it only at a Main-declared material checkpoint.

## Last checkpoint

- Checkpoint: `<CHECKPOINT_ID>`
- Date: `<DATE>`
- Evidence: `<EVIDENCE_REFERENCE>`

## Current phase

- Phase: `<PROJECT_PHASE>`
- Gate state: `<WAITING|ELIGIBLE|RUNNING|READY|BLOCKED>`

## Active workstreams

| Workstream | Task | State | Owner/contract | Note |
|---|---|---|---|---|
| `<WORKSTREAM>` | `<TASK_ID>` | `<STATE>` | `<OWNER_OR_CONTRACT>` | `<NOTE>` |

## Canonical inputs

| Input | Accepted identity/version | Evidence |
|---|---|---|
| `<INPUT_ARTIFACT>` | `<IDENTITY_OR_VERSION>` | `<EVIDENCE_REFERENCE>` |

## Frozen decisions

| Decision ID | Decision | Applies to |
|---|---|---|
| `<DECISION_ID>` | `<FROZEN_DECISION>` | `<SCOPE>` |

## Open decisions and blockers

| ID | Type | Evidence | Required owner/action |
|---|---|---|---|
| `<ITEM_ID>` | `<DECISION_OR_BLOCKER>` | `<EVIDENCE_REFERENCE>` | `<NEXT_OWNER_OR_ACTION>` |

## Canonical artifacts

| Artifact | State | Evidence |
|---|---|---|
| `<OUTPUT_ARTIFACT>` | `<ACCEPTED_STATE>` | `<EVIDENCE_REFERENCE>` |

## Next gate / next allowed action

- Gate: `<NEXT_GATE>`
- Allowed action: `<NEXT_ALLOWED_ACTION>`
- Explicitly not authorized: `<OUT_OF_SCOPE_OR_DOWNSTREAM_ACTION>`
