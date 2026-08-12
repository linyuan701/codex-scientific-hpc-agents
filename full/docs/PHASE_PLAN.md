# Phase plan

This file documents stable project dependencies and Main-owned gates. It is not an executable workflow engine. Current status belongs in `docs/PROJECT_STATE.md`.

## Seven-field phase contract

For each major phase, record exactly:

1. **Objective:** `<PHASE_OUTCOME>`
2. **Entry gate / dependencies:** `<REQUIRED_READY_TASKS_OR_ACCEPTED_ARTIFACTS>`
3. **Frozen inputs:** `<CANONICAL_INPUTS>`
4. **Frozen scientific / method decisions:** `<DECISION_IDS_OR_FIXED_POLICY>`
5. **Allowed work:** `<AUTHORIZED_SCOPE>`
6. **Acceptance / exit gate:** `<EVIDENCE_MAIN_MUST_ACCEPT>`
7. **Open decisions / exception routing:** `<BLOCKERS_AND_ROUTE_TO_MAIN>`

Only Main opens phases or tasks, determines eligibility, accepts exit gates, and routes exceptions. Task states are `WAITING`, `ELIGIBLE`, `RUNNING`, `READY`, and `BLOCKED`; these are distinct from scheduler states.

## Generic dependency-DAG example

```text
<SOURCE_READINESS>
  -> <PREPARATION_A>
  -> <PREPARATION_B>

<PREPARATION_A> READY AND <METHOD_POLICY> FROZEN
  -> <COMPUTE_TASK_SET>
      -> <SYNTHESIS>

<PREPARATION_B>
  -> <INDEPENDENT_REVIEW>
```

Independent eligible branches may proceed without waiting for unrelated blocked branches when Main accepts the relevant entry gates. Upstream completion does not automatically open downstream work.

## Batch convention

Create a phase-specific manifest when a batch begins. Main derives eligible rows from accepted dependencies and gates. Task counts, array bounds, and concurrency come from the current eligible rows and execution contract; they are never permanent architecture constants.

Homogeneous rows may use a Slurm array. Heterogeneous tasks should use appropriate separate submissions. The worker returns terminal evidence for Main acceptance; scheduler completion alone does not make a task `READY`.
