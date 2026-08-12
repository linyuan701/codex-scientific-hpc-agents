# Execution contract template

Use this template when the main agent delegates implementation or execution.

## Objective

State one concrete outcome.

## Eligibility and scope

- Main-owned task state: `ELIGIBLE`
- Authorized task IDs or manifest rows: `<TASK_ID_OR_ELIGIBLE_SET>`
- Downstream continuation: `not authorized` unless explicitly stated

## Authorized inputs

- `<PROJECT_ROOT>/path/to/input`
- `<REMOTE_PROJECT_ROOT>/path/to/input` (`remote-only/unverified` until checked)

## Authorized outputs

- `<PROJECT_ROOT>/path/to/new-output`

State whether an existing output may be resumed. Default: refuse overwrite.

## Permitted edits and commands

- Files that may be edited: `<EXACT_PATHS_OR_GLOBS>`
- Read-only inspection: `<SCOPE>`
- Local checks: `<EXACT_CHECKS>`
- Remote commands: `<EXACT_COMMANDS_OR_COMMAND_CLASS>`
- Slurm submission: `not authorized` or one resolved command with script and arguments
- Batch manifest: `<PHASE_SPECIFIC_MANIFEST_OR_NOT_APPLICABLE>`

Everything else is out of scope.

## Fixed scientific parameters

| Parameter | Fixed value | Evidence or owner |
|---|---|---|
| `<PARAMETER>` | `<VALUE>` | `<SOURCE>` |

The worker must not infer or optimize unspecified scientific parameters.

## Fixed resource limits

| Resource | Limit |
|---|---|
| Partition | `<PARTITION_OR_NOT_AUTHORIZED>` |
| CPUs | `<COUNT>` |
| Memory | `<LIMIT>` |
| Time | `<LIMIT>` |

No automatic escalation, partition switch, retry, or resubmission.

## Required validation

Choose checks proportional to the change:

- local demonstrated fix: affected path only;
- changed interface/schema/contract: directly affected boundary;
- new or materially changed workflow: appropriate static/dry-run/fixture/smoke/representative preflight before first production use.

List the exact success criteria.

## Stop conditions

Stop and return evidence if:

- a required input is missing or contradicts the contract;
- an output would be overwritten without authorization;
- a scientific parameter or method choice is unresolved;
- resources or scope would need to change;
- the resolved command differs materially from the authorized command;
- an additional task or downstream phase would need to be opened;
- a destructive action becomes necessary;
- a runtime approval is denied.

## Decision return

```text
NEEDS_MAIN_DECISION
Evidence: <concise observed facts>
Unresolved choice: <decision the main agent must make>
Why the contract is insufficient: <missing authority or fixed value>
```

The subagent returns this to the main agent and does not ask the user directly.

## Completion return

1. What changed or ran.
2. Minimal validation and result.
3. Outputs or job reference.
4. Blocker or decision point, if any.
