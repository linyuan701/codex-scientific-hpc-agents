# Non-blocking Slurm workflow

## Principle

Treat batch execution as an asynchronous state transition. The worker prepares, submits once, may check status once immediately, records the scheduler reference/state, and returns. It does not occupy a task with `sleep` or delayed/repeated polling.

## 1. Inspect

Use read-only checks to establish:

- required input paths and minimal schemas;
- output destination and overwrite policy;
- script and resolved arguments;
- environment/module/container assumptions;
- expected resources, stdout, and stderr paths.

Login nodes are for lightweight inspection. Full scans or full object loads belong in a batch job.

## 2. Preflight

For a new or materially changed workflow, run the checks appropriate to its risk before first production submission. This can include static parsing, a dry-run, a small fixture, a smoke job, or a representative bounded input.

For a demonstrated local fix in an established workflow, validate the affected path and any directly changed execution contract only. Reuse established validation for unchanged inputs, resources, paths, and wrappers unless new evidence contradicts it.

## 3. Authorize the workflow

The main-agent contract records:

- exact script and arguments;
- inputs and output root;
- scientific parameters;
- partition, CPU, memory, and time limits;
- retry/resubmission policy (default: none);
- success criteria and required outputs.
- eligible task IDs or manifest rows;
- array bounds and concurrency when homogeneous rows use an array.

This is scientific/workflow authorization. It is separate from Codex runtime approval for the command.

Batch cardinality comes from the current eligible manifest rows. Do not hard-code a global number of work units or force heterogeneous tasks into one array.

## 4. Submit once

Example shape only:

```text
ssh <HPC_HOST> "cd <REMOTE_PROJECT_ROOT> && sbatch path/to/workflow.sbatch --input <INPUT> --output <OUTPUT>"
```

Resolve and review the actual command before submission. Do not place credentials in commands or repository files.

## 5. Return immediately

Report:

- submission command with secrets omitted;
- scheduler job reference;
- output and log locations;
- validation performed before submission;
- what event should trigger a later status check.

After `sbatch`, perform at most one immediate non-blocking status check. If the job is still nonterminal, return its reference and observed state.

Do not run `sleep`, delayed polling, repeated scheduler polling, or an open-ended monitor in the same execution task.

## 6. Follow up separately

Check scheduler status through a later explicit request, scheduled monitor, or separate task. A pending or running state is expected, not a blocker.

When a job fails, collect evidence and return it to the main agent. Do not automatically retry, resubmit, switch partitions, enlarge resources, or increase concurrency. Scheduler `COMPLETED` does not make the project task `READY`; Main accepts the exit gate.
