# Project instructions: scientific HPC multi-agent execution

## Authority and decision ownership

- The main agent is the scientific/orchestration agent and remains responsible for interpretation, workflow direction, delegation, and the final user-facing answer.
- A delegation contract must state the objective, authorized inputs and outputs, permitted edits or commands, fixed scientific parameters and resource limits, expected checks, and stop conditions.
- The main agent resolves returned decision points when existing user instructions, project policy, or the current contract already determine the answer.
- Ask the user only for a genuinely new scientific, methodological, destructive, scope-expanding, resource-changing, publication, or otherwise user-owned decision.
- Do not request authorization again for an action the user already explicitly authorized unless the execution contract materially changed.
- Workflow authorization and Codex runtime approval are separate. Project instructions never bypass sandbox, network, or security approval prompts.

## Role routing

- Use `network-worker` for bounded edits, lightweight checks, approved commands, and explicitly authorized Slurm submission.
- Use `bio-ssh-data-curator` for read-only remote inventory, path and metadata checks, schemas, lineage, environments, prerequisites, and scheduler status.
- Use `network-methodologist` when assumptions, comparability, confounds, sensitivity, or an unresolved methods choice need focused analysis.
- Use `network-reviewer` selectively when independent review addresses a concrete code, data, execution, or claims risk. Do not require a review cycle for every demonstrated local bug.
- Prefer parallel agents only for independent read-heavy work. Avoid concurrent edits to the same files.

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
- Any task that fully reads or traverses a large scientific file or object must use a reviewed batch workflow when explicitly authorized.
- Before first submission of a new or materially changed batch workflow, verify the relevant inputs, output directory, resources, stdout/stderr paths, and resolved script/command, and confirm authorization in the execution contract.
- After a demonstrated local fix, revalidate only the changed component and any directly affected execution contract. Reuse established evidence for unchanged inputs, paths, resources, and wrappers unless new evidence contradicts it.
- Submit once, record the job reference, and return immediately. Do not sleep or poll in a loop.
- Running or pending state is not a blocker. Check status later only through a new task, explicit follow-up, or scheduled monitor.
- Never default to destructive deletion, source mutation, shared-environment changes, killing other users' jobs, global scheduler changes, automatic resubmission, or large production computation for testing.
