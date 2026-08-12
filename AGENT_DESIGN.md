# Agent design

## Purpose

This repository separates scientific authority, bounded execution, evidence collection, and independent review. The separation reduces decision drift without turning every small code fix into a full workflow audit.

## Roles

### Main scientific/orchestration agent

The main agent remains in the user-facing task. It:

- interprets the scientific objective and current evidence;
- identifies the real decision point;
- decides whether inspection, implementation, review, or Slurm execution is warranted;
- writes narrow execution contracts for subagents;
- resolves decisions already covered by user instructions or project policy;
- asks the user only for genuinely new scientific, methodological, destructive, scope-expanding, resource-changing, publication, or other user-owned decisions;
- synthesizes evidence and owns the final scientific interpretation.

The main agent is defined primarily by the package's `AGENTS.md` and top-level `.codex/config.toml`; it is not a custom subagent profile.

### Contract-driven execution worker

The worker can inspect files, make scoped edits, run lightweight checks, and submit an explicitly authorized Slurm job. It cannot independently change scientific parameters, resources, workflow direction, project instructions, or unrelated components.

The worker receives a contract containing:

- objective;
- authorized inputs and outputs;
- permitted edits and commands;
- fixed scientific parameters and resource limits;
- required validation;
- stop conditions;
- return format.

If the contract is insufficient, the worker returns `NEEDS_MAIN_DECISION` rather than deciding or asking the user.

### Read-only SSH/data curator

The curator inventories remote paths, metadata, schemas, lineage, environments, prerequisites, and scheduler status. It is read-only by default. Lightweight inspection may occur on a login node; work that fully reads or traverses large scientific data belongs in a reviewed batch job and requires an explicit contract.

### Optional methodologist

The methodologist reviews assumptions, comparability, confounds, sensitivity analyses, and evidence needed to support a scientific conclusion. It reports options and evidence; it does not implement code or close decisions.

### Optional reviewer

The reviewer independently checks a concrete risk: code/data-contract mismatch, unsupported claims, unsafe execution, data mutation, missing failure handling, or inadequate validation. Review is selective. A demonstrated local bug does not automatically require a separate review cycle.

## Decision routing

```mermaid
flowchart TD
    U["User request"] --> M["Main scientific/orchestration agent"]
    M --> C["Narrow execution contract"]
    C --> W["Worker or read-only specialist"]
    W -->|"Completed with evidence"| M
    W -->|"NEEDS_MAIN_DECISION"| M
    M -->|"Covered by existing authority"| C2["Revised or continued contract"]
    C2 --> W
    M -->|"Genuinely new user-owned choice"| U
    M --> F["Interpretation and handoff"]
```

`NEEDS_MAIN_DECISION` is an inter-agent workflow signal, not a runtime permission mechanism. A sandbox approval can still appear during an otherwise fully authorized contract.

## Minimal change and proportional validation

Validation follows the change boundary:

| Change type | Expected validation |
|---|---|
| Demonstrated local bug in an established workflow | Exercise the affected code path and directly affected contract only |
| Interface, schema, or execution-contract change | Validate producers/consumers at the changed boundary |
| New or materially changed workflow | Static checks plus dry-run, fixture, smoke, or representative preflight appropriate to the risk before first production use |
| Source-data transfer or new trust boundary | Integrity/schema validation proportional to ambiguity and impact |

Do not automatically add wrappers, retries, snapshots, checksums, manifests, parameterization, fixtures, or broad audits. Add them only when the workflow contract or a concrete failure mode justifies them.

## Slurm execution model

Slurm work is event-driven, not a polling loop:

1. inspect and prepare;
2. preflight new or materially changed batch workflows;
3. obtain or confirm scientific/workflow authorization in the main-agent contract;
4. obtain any separate Codex runtime approval required for the command;
5. submit once;
6. record the job reference and return immediately;
7. check status later only in response to a new task, scheduled monitor, or explicit follow-up.

Running or pending state is not itself a blocker. Do not use `sleep`, repeated status polling, automatic retry, or resource escalation.

## Concurrency

Parallelize only independent, read-heavy work. Avoid concurrent edits to the same files. Methodology and review tasks can run independently when their evidence sets do not depend on an unfinished edit.
