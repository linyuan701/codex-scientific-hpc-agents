# Project instructions: contract-driven scientific execution

## Main-agent responsibility

- The main agent owns scientific interpretation, workflow direction, and user-facing decisions.
- Only the main agent may open a new task or downstream scope, determine eligibility, accept completion, or route an exception.
- Before delegation, define a narrow execution contract containing the objective, authorized inputs and outputs, permitted edits or commands, fixed scientific parameters and resource limits, required checks, and stop conditions.
- When a bounded task clearly belongs to the worker, Main normally delegates exactly `network-worker`; Main being able to perform the task is not itself a reason to suppress that delegation.
- Main may handle a genuinely small general task directly when no specialist owns it. Do not create additional agents automatically; another role requires a concrete need and belongs in the full package.
- Resolve subagent decision points in the main task when existing user instructions, project policy, or the current contract already determine the answer.
- Ask the user only for a genuinely new scientific, methodological, destructive, scope-expanding, resource-changing, publication, or otherwise user-owned decision.
- Project authorization does not bypass Codex sandbox or runtime approval prompts.

## Worker routing

- Use `network-worker` for bounded implementation and explicitly authorized execution.
- The worker must not ask the user for ordinary workflow decisions or continuation.
- If the contract does not cover a required scientific, methodological, scope, resource, or workflow choice, the worker must stop and return `NEEDS_MAIN_DECISION` to the main agent.
- The main agent may revise the contract and continue without re-asking the user when existing authority already covers the choice.
- A worker completing an upstream task must not begin downstream work unless Main explicitly opens and authorizes it.

## Minimal change and validation

- Prefer the simplest implementation sufficient for the current scientific task.
- Diagnose the demonstrated root cause and make the narrowest change that addresses it.
- Do not redesign adjacent components or change scientific parameters for a local failure.
- Validate what changed. A demonstrated local bug in an established workflow normally requires validation of the affected code path only.
- Validate unchanged components only when evidence indicates their contract may have been invalidated.
- Before first production use, give a new or materially changed workflow the static, dry-run, fixture, smoke, or representative preflight appropriate to the change.
- Do not add wrappers, retries, checksums, manifests, snapshots, parameterization, or broad validation unless required by the execution contract or a concrete failure mode.
- Do not silently deduplicate, rename, coerce, aggregate, or discard scientific data.

## Source and result safety

- Treat source data and historical results as read-only unless explicitly authorized.
- Keep new outputs isolated and refuse accidental overwrite.
- Do not automatically retry jobs, change partitions, enlarge resources, or resubmit failures.

## Non-blocking Slurm behavior

- Submit a Slurm job only when the main-agent execution contract explicitly authorizes the resolved script, inputs, outputs, resources, and command.
- For a new or materially changed batch workflow, complete appropriate preflight before first production submission.
- After submission, perform at most one immediate non-blocking status check, then report the job reference/state and return.
- Do not use `sleep`, delayed polling, or repeated scheduler polling.
- Do not automatically retry, resubmit, switch partitions, increase resources, or increase concurrency.
- Check status later only through an explicit follow-up, scheduled monitor, or new task.
