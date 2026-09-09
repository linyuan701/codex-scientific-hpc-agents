# Agent design

## Purpose

This repository separates scientific authority, canonical project state, bounded execution, evidence collection, and independent review. The separation reduces decision drift without turning the package into a workflow engine or every small code fix into a full workflow audit.

## Roles

### Main scientific/orchestration agent

The main agent remains in the user-facing task. It:

- interprets the scientific objective and current evidence;
- identifies the real decision point;
- decides whether inspection, implementation, review, or Slurm execution is warranted;
- exclusively opens phase/task scope, determines eligibility, accepts gates, and routes exceptions;
- writes narrow execution contracts for subagents;
- resolves decisions already covered by user instructions, project policy, or frozen contracts;
- asks the user only for genuinely new scientific, methodological, destructive, scope-expanding, resource-changing, publication, or other user-owned decisions;
- synthesizes evidence and owns the final scientific interpretation.

The main agent is defined primarily by the package's `AGENTS.md` and top-level `.codex/config.toml`; it is not a custom subagent profile.

### Selective single-specialist delegation

Avoiding unnecessary multi-agent fan-out is not the same as avoiding specialist delegation. When one bounded task has a clear role owner, Main normally delegates exactly that specialist even when Main could technically complete the task itself. Main may handle a genuinely small general task directly when no specialist owns it, delegation overhead would be disproportionate, or the task requires a decision reserved for Main or the user.

Do not automatically add a second specialist after the primary one. A second role needs a concrete methodological, review, provenance/checkpoint, environment, data-inspection, or execution gate. This reduces duplicated context and fan-out without suppressing legitimate specialist work.

### Optional project historian

The full package adds a canonical project-state keeper for long-running work. The historian writes only material, Main-authorized checkpoints to:

- `docs/PROJECT_STATE.md` for current truth;
- `docs/DECISION_LOG.md` for accepted decision rationale;
- `manifests/RUN_LEDGER.tsv` for material formal-run evidence.

It is not a transcript summarizer, scientific decision maker, execution worker, SSH/Slurm agent, or agent-configuration editor. It does not run after every message and does not monitor in the background. Ambiguous canonical state returns `NEEDS_MAIN_DECISION`.

In the run ledger, `state` is the relevant execution or terminal state, while `result` is the project consequence accepted by Main. Record material formal runs, not every debug submission.

### Contract-driven execution worker

The worker can inspect files, make scoped edits, run lightweight checks, and submit explicitly authorized Slurm work. It cannot independently change scientific parameters, resources, workflow direction, project instructions, eligibility, gates, or unrelated components.

The worker receives a contract containing:

- objective;
- authorized inputs and outputs;
- permitted edits and commands;
- fixed scientific parameters and resource limits;
- eligible task or manifest selection;
- required validation;
- stop conditions;
- return format.

If the contract is insufficient, the worker returns `NEEDS_MAIN_DECISION` rather than deciding or asking the user.

### Read-only SSH/data curator

The curator inventories remote paths, metadata, schemas, lineage, environments, prerequisites, and scheduler status. It is read-only. Lightweight inspection may occur on a login node. When formal batch inspection is required, the curator specifies the evidence target, inputs, and proposed job; only the worker may submit it under a Main-issued contract.

### Optional methodologist

The methodologist reviews assumptions, comparability, confounds, sensitivity analyses, and evidence needed to support a scientific conclusion. It reports options and evidence; it does not implement code or close decisions.

### Optional reviewer

The reviewer independently checks a concrete risk: code/data-contract mismatch, unsupported claims, unsafe execution, data mutation, missing failure handling, or inadequate validation. Review is selective. A demonstrated local bug does not automatically require a separate review cycle.

## Role registry and routing audit

The full package ships static metadata in `full/harness/` to keep custom-agent profiles, documented role ownership, routing expectations, aliases, and declared context boundaries aligned. It is a configuration/audit aid only: it does not select agents, dispatch tasks, create a workflow engine, or construct broad historical context.

The canonical specialist names are `project-historian`, `bio-ssh-data-curator`, `network-worker`, `network-methodologist`, and `network-reviewer`. The compatibility alias `historian/statekeeper` resolves only to `project-historian` in this audit metadata; users should still select the canonical custom-agent profile in Codex.

Context is contract-scoped. A task specialist receives the current delegated contract and necessary evidence, not a whole-project transcript. The historian receives the previous canonical checkpoint plus an accepted delta only.

## Decision routing

```mermaid
flowchart TD
    U["User request"] --> M["Main scientific/orchestration agent"]
    M --> G["Dependency and gate evaluation"]
    G --> C["Eligible task and narrow contract"]
    C --> W["Worker or read-only specialist"]
    W -->|"Completed with evidence"| M
    W -->|"NEEDS_MAIN_DECISION"| M
    M -->|"Covered by existing authority"| C2["Revised or continued contract"]
    C2 --> W
    M -->|"Genuinely new user-owned choice"| U
    M --> F["Gate acceptance, interpretation, and handoff"]
```

`NEEDS_MAIN_DECISION` is an inter-agent workflow signal, not a runtime permission mechanism. A sandbox approval can still appear during an otherwise fully authorized contract.

## Canonical state and material checkpoints

Conversation history is not the canonical project record. At a material checkpoint, Main asks:

1. Would future work risk being incorrect if this fact were forgotten?
2. Is the fact sufficiently validated or frozen to become canonical?
3. Does it change current state, a contract, blocker, gate, artifact, or next allowed action?

Checkpoint examples include a phase gate transition, a frozen method decision, a canonical input/output change, a blocker opening or closing, an accepted formal run, a major batch checkpoint, a project-direction change, or a conversation handoff. Stable facts are recorded; message-by-message narration is not.

## Phase contracts and dependency DAG

Every major phase in the full pattern has seven fields:

1. Objective
2. Entry gate / dependencies
3. Frozen inputs
4. Frozen scientific / method decisions
5. Allowed work
6. Acceptance / exit gate
7. Open decisions / exception routing

The phase plan is documentation owned by Main and the Agent Design workstream, not executable state-machine configuration. Dependencies form a project-specific DAG. Tasks use `WAITING`, `ELIGIBLE`, `RUNNING`, `READY`, and `BLOCKED`, separately from scheduler states. A scheduler `COMPLETED` state does not imply project `READY`; Main must accept the exit gate.

Main may open independent eligible tasks without waiting for unrelated blocked branches. A worker completing one task cannot open its downstream task.

## Minimal change and proportional validation

Validation follows the change boundary:

| Change type | Expected validation |
|---|---|
| Demonstrated local bug in an established workflow | Exercise the affected code path and directly affected contract only |
| Interface, schema, or execution-contract change | Validate producers/consumers at the changed boundary |
| New or materially changed workflow | Static checks plus dry-run, fixture, smoke, or representative preflight appropriate to the risk before first production use |
| Source-data transfer or new trust boundary | Integrity/schema validation proportional to ambiguity and impact |

Do not automatically add wrappers, retries, snapshots, checksums, manifests, parameterization, fixtures, or broad audits. Add them only when the workflow contract or a concrete failure mode justifies them.

## Batch and Slurm execution model

Phase-specific manifests describe the current eligible compute set. Cardinality comes from the manifest and accepted project state; never encode a permanent number of datasets, work units, variants, chromosomes, cohorts, or other tasks.

```text
Main
-> dependency/gate evaluation
-> eligible task set
-> worker
-> phase-specific manifest
-> homogeneous Slurm array or appropriate submissions
-> terminal evidence and acceptance
-> READY normal path
-> BLOCKED exception path -> Main
```

Homogeneous rows may use a Slurm array. Heterogeneous tasks should use appropriate separate submissions. Array bounds and concurrency are contract dimensions derived from the eligible rows, not global constants.

Slurm work is event-driven, not a polling loop:

1. inspect and prepare;
2. preflight new or materially changed batch workflows;
3. confirm workflow authorization in the Main-issued contract;
4. obtain any separate Codex runtime approval required for the command;
5. submit once;
6. perform at most one immediate non-blocking status check;
7. record the job reference/state and return immediately;
8. check status later only in response to a new task, scheduled monitor, or explicit follow-up.

Running or pending state is not itself a blocker. Do not use `sleep`, delayed or repeated scheduler polling, automatic retry/resubmission, partition switching, resource escalation, or concurrency increases.

## Parallelism

Agent parallelism is for independent cognitive or evidence work: curator inspection, methodologist analysis, reviewer review, and historian checkpoints. Avoid concurrent edits to the same files. Do not create one Codex agent or conversation per compute task; HPC parallelism belongs to the scheduler. Select one primary role before considering parallel work; do not treat every bounded task as a multi-agent task.

## Workstream separation

The Agent Design workstream owns `AGENTS.md`, `.codex/config.toml`, `.codex/agents/*.toml`, role boundaries, historian behavior, and phase/gate architecture. Scientific workstreams should route architecture problems back to Agent Design rather than casually editing those files.

For long-running work, one major phase or logical workstream per conversation is a useful default, not a UI requirement. When context grows too long, write a material historian checkpoint and continue from canonical state rather than creating a conversation per compute task.
