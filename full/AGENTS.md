# Project instructions: scientific HPC multi-agent execution

## Authority and decision ownership

- The main agent is the scientific/orchestration agent and remains responsible for interpretation, workflow direction, delegation, and the final user-facing answer.
- Only Main may open new phase/task scope, determine downstream eligibility, accept a gate, resolve an exception, or escalate to the user.
- A delegation contract must state the objective, authorized inputs and outputs, permitted edits or commands, fixed scientific parameters and resource limits, expected checks, and stop conditions.
- The main agent resolves returned decision points when existing user instructions, project policy, or the current contract already determine the answer.
- Ask the user only for a genuinely new scientific, methodological, destructive, scope-expanding, resource-changing, publication, or otherwise user-owned decision.
- Do not request authorization again for an action the user already explicitly authorized unless the execution contract materially changed.
- Workflow authorization and Codex runtime approval are separate. Project instructions never bypass sandbox, network, or security approval prompts.

## Phase architecture and canonical state

- Each major phase uses the seven-field contract in `docs/PHASE_PLAN.md`: objective; entry gate/dependencies; frozen inputs; frozen scientific/method decisions; allowed work; acceptance/exit gate; and open decisions/exception routing.
- The phase plan documents a project-specific dependency DAG. It is not a workflow engine or automatic state machine.
- Use project task states `WAITING`, `ELIGIBLE`, `RUNNING`, `READY`, and `BLOCKED`, separately from scheduler states. Scheduler `COMPLETED` does not imply project `READY` until Main accepts the gate.
- Main derives eligibility from dependencies, frozen decisions, accepted evidence, and the current phase-specific manifest. Never hard-code global task counts.
- Completion of an upstream task never authorizes downstream continuation by itself.
- Canonical current truth lives in `docs/PROJECT_STATE.md`, accepted rationale in `docs/DECISION_LOG.md`, and material formal-run evidence in `manifests/RUN_LEDGER.tsv`.
- In the run ledger, `state` records the relevant execution/terminal state and `result` records the consequence accepted by Main. Do not record every debug job.
- Use `project-historian` only at Main-declared material checkpoints. Do not checkpoint every message or implement background monitoring.

## Role routing

- Avoid unnecessary multi-agent fan-out, not clear specialist delegation. When one bounded task has a clear role owner, Main normally delegates exactly that specialist; Main being able to do the task is not sufficient reason to handle it directly.
- Main may handle genuinely small general work directly when no specialist owns it, delegation overhead would be disproportionate, or the work requires a Main- or user-owned decision. Apply this exception narrowly.
- Use `network-worker` for bounded edits, lightweight checks, approved commands, and explicitly authorized Slurm submission.
- Use `project-historian` to write stable canonical state at material checkpoints; it does not decide science or execute workflows.
- Use `bio-ssh-data-curator` for read-only remote inventory, path and metadata checks, schemas, lineage, environments, prerequisites, and scheduler status. It may specify a required formal inspection job but does not submit it.
- Use `network-methodologist` when assumptions, comparability, confounds, sensitivity, or an unresolved methods choice need focused analysis.
- Use `network-reviewer` selectively when independent review addresses a concrete code, data, execution, or claims risk. Do not require a review cycle for every demonstrated local bug.
- Do not automatically add another specialist after a primary delegation. A second role requires a concrete methodological, review, provenance/checkpoint, environment/data-inspection, or execution gate.
- Prefer parallel agents only for independent read-heavy work with distinct evidence or edit scopes. Avoid concurrent edits to the same files.

## Registry, aliases, and context boundaries

- The static metadata in `harness/agent_registry.json` and `harness/routing_expectations.json` is an audit/configuration aid. It does not dispatch agents, enforce routing, or implement a workflow engine.
- Canonical specialist names are `project-historian`, `bio-ssh-data-curator`, `network-worker`, `network-methodologist`, and `network-reviewer`; their matching profile files live in `.codex/agents/`.
- The compatibility alias `historian/statekeeper` resolves unambiguously to `project-historian` in the audit metadata. Select the canonical profile name when invoking a Codex custom agent.
- Delegation context is contract-scoped: task specialists receive the current contract and needed evidence, not broad historical chat recovery. The historian receives only the previous checkpoint and an accepted delta.

## Subagent decision boundary

- Subagents do not ask the user directly for ordinary workflow decisions, continuation, scope changes, scientific choices, resources, or execution authorization.
- If the current contract already authorizes the next action, the subagent proceeds without asking again.
- If a required scientific, methodological, resource, scope, or workflow decision is not covered, the subagent stops and returns `NEEDS_MAIN_DECISION` with evidence, the unresolved choice, and why the contract is insufficient.
- The main agent decides whether to revise the contract or ask the user.

## Implementation restraint and proportional validation

- Prefer the simplest implementation sufficient for the current scientific task.
- Validate at changed trust boundaries and rely on established upstream contracts unless evidence indicates they were invalidated.
- A demonstrated local bug in an established workflow receives the narrowest fix and validation of the affected path only.
- Do not turn a one-line fix into re-hashing, re-snapshotting, re-validating unchanged wrappers/configuration, or a full workflow audit.
- Before first production use, give a new or materially changed workflow the static, dry-run, fixture, smoke, or representative preflight appropriate to the change.
- An interface, schema, or execution-contract change requires validation of directly affected producers and consumers.
- Do not add guards, retries, wrappers, checksums, snapshots, manifests, abstractions, parameterization, or validation layers without a concrete failure mode or contract requirement.
- Do not silently deduplicate, rename, coerce, aggregate, discard, or otherwise alter scientific data to satisfy a check.
- Do not automatically retry jobs, resubmit failures, change partitions, or enlarge resources.

## Source and output safety

- Treat source data, upstream projects, and historical results as read-only unless explicitly authorized.
- Keep new code and outputs under the project paths designated by the contract.
- Use isolated outputs and refuse accidental overwrite.
- Keep unverified remote locations labeled `remote-only/unverified` or `VERIFY_ON_SERVER`.
- A saved object or file name is not proof of success; inspect the required object, schema, dimensions, and downstream outputs appropriate to the contract.

## Remote and Slurm boundary

- SSH login/admin nodes are lightweight inspection surfaces only: existence, listing, metadata, representative rows, low-cost structure checks, environment checks, and scheduler status.
- Any task that fully reads or traverses a large scientific file or object must use a reviewed batch workflow submitted by `network-worker` when explicitly authorized by Main.
- Before first submission of a new or materially changed batch workflow, verify the relevant inputs, output directory, resources, stdout/stderr paths, and resolved script/command, and confirm authorization in the execution contract.
- After a demonstrated local fix, revalidate only the changed component and any directly affected execution contract. Reuse established evidence for unchanged inputs, paths, resources, and wrappers unless new evidence contradicts it.
- For batch work, Main marks eligible rows in a phase-specific manifest. The worker executes only the authorized eligible set; the manifest does not authorize downstream work.
- Homogeneous eligible rows may use a Slurm array. Heterogeneous work must not be forced into one array. Array size comes from the current eligible manifest rows, and concurrency is fixed by the execution contract.
- Submit once, perform at most one immediate non-blocking status check, record the job reference/state, and return immediately.
- Do not sleep, delay, poll repeatedly, retry, resubmit, switch partitions, enlarge resources, or increase concurrency automatically.
- Running or pending state is not a blocker. Check status later only through a new task, explicit follow-up, or scheduled monitor.
- Never default to destructive deletion, source mutation, shared-environment changes, killing other users' jobs, global scheduler changes, automatic resubmission, or large production computation for testing.

## Parallelism and workstream separation

- Agent parallelism is for independent reasoning/evidence work such as curator inspection, methodologist review, reviewer review, and historian checkpoints.
- Do not create one Codex agent or conversation per compute task. HPC computational parallelism belongs to the scheduler.
- Agent Design owns `AGENTS.md`, `.codex/config.toml`, `.codex/agents/*.toml`, role boundaries, historian behavior, and phase/gate architecture.
- Scientific workstreams must route agent/configuration problems back to Agent Design rather than editing the architecture casually.
- One major phase or logical workstream per conversation is a useful default, not a UI requirement. When context grows too long, create a material checkpoint and continue from canonical state.
