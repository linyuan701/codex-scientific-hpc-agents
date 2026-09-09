# Codex Scientific HPC Agents

A reusable, project-scoped Codex multi-agent design for scientific workflows on local and Slurm-based HPC systems.

The design keeps scientific judgment in the main agent, delegates bounded implementation to a contract-driven worker, supports read-only remote inspection, and routes uncovered decisions back to the main agent with `NEEDS_MAIN_DECISION`.

## Choose a package

| Package | Best for | Included design |
|---|---|---|
| `minimal/` | Smaller scientific projects and bounded local or HPC tasks | Main scientific/orchestration agent plus a contract-driven worker; no persistent state layer required |
| `full/` | Long-running phased programs, HPC batches, specialist review, and conversation handoffs | Main plus optional historian, curator, methodologist, reviewer, canonical state templates, and the execution worker |

The historian and state templates are optional design patterns for projects that need durable cross-conversation state. They are not required overhead for every Codex project. Copy the selected package into the scientific repository and review every instruction, template, and model choice before use.

## Three separate control layers

These layers solve different problems and must not be treated as interchangeable.

| Layer | Stored where | Governs | Does not grant |
|---|---|---|---|
| Project-level agent configuration | Repository `AGENTS.md` and `.codex/` | Role boundaries, delegation, scientific safeguards, execution contracts, and validation scope | Sandbox escape, network access, or permission to make an undecided scientific change |
| Codex execpolicy/runtime permissions | Usually user-level `~/.codex/rules/*.rules`, sandbox settings, and approval prompts | Whether a concrete command may run outside the sandbox or use a protected capability | Scientific approval, workflow scope, Slurm resource changes, or permission to publish results |
| Scientific/workflow decision routing | Main-agent instructions and execution contracts | Who owns scientific choices and how subagents return new decision points | Runtime permission to execute a command |

A command can be scientifically authorized but still require a Codex runtime approval. Conversely, an allowed command prefix does not authorize a scientific analysis, job submission, resource change, or publication.

## Core behavior

1. The main agent interprets the request and owns scientific and workflow decisions.
2. The main agent delegates only a bounded contract with fixed scope, inputs, outputs, parameters, resources, checks, and stop conditions.
3. The worker makes the smallest authorized change and validates only the affected path unless the contract changed.
4. Read-only specialists gather evidence without silently expanding into implementation.
5. For a bounded task with one clear specialist owner, Main normally delegates exactly that specialist. Main's ability to do the work is not itself a reason to suppress delegation.
6. Main handles genuinely small general tasks directly when no specialist owns them; it does not automatically fan out to additional agents.
7. A subagent never asks the user for ordinary continuation or workflow decisions. It returns a structured `NEEDS_MAIN_DECISION` to the main agent.
8. The main agent resolves already-authorized choices itself and asks the user only for genuinely new user-owned decisions.
9. Main exclusively opens task or phase scope, determines downstream eligibility, accepts gates, and routes exceptions. Upstream completion never starts downstream work automatically.
10. In the full package, the historian writes material checkpoints to canonical state artifacts rather than summarizing transcripts.
11. Dependencies form a project-specific DAG. Eligible tasks and batch cardinality come from current state and phase-specific manifests, not hard-coded counts.
12. Agent parallelism handles independent reasoning or evidence work; HPC parallelism belongs to the scheduler. Homogeneous compute tasks may use manifest-driven Slurm arrays.
13. Slurm submission is non-blocking: submit once when authorized, optionally check status once immediately, report the job reference/state, and return. Do not sleep or poll repeatedly.

See [AGENT_DESIGN.md](AGENT_DESIGN.md) for the architecture and [SETUP.md](SETUP.md) for installation.

## Safety defaults

- Source data and historical results are read-only unless a contract explicitly says otherwise.
- New or materially changed workflows receive preflight appropriate to the change before first production use.
- A demonstrated local fix in an established workflow is validated only on the affected path unless it changes an interface or execution contract.
- No automatic Slurm retry, resubmission, partition switch, or resource escalation.
- Runtime approvals remain active even when project instructions authorize a workflow action.
- Environment-specific values use placeholders such as `<USERNAME>`, `<HPC_HOST>`, `<PROJECT_ROOT>`, and `<REMOTE_PROJECT_ROOT>`.

## V2 is an orchestration pattern

The full package documents phase gates, task eligibility, state checkpoints, and batch manifests. It does not implement a workflow engine, background monitor, or automatic state machine. Main applies the documented contracts using current evidence and explicit authority.

The full package also includes a static role-registry and routing-consistency audit under `full/harness/`. It checks package metadata and documents runtime regression scenarios; it does not dispatch agents, construct broad historical context, or enforce workflow decisions.

## Documentation basis

The file layout follows current official Codex support for repository-level `AGENTS.md`, project-scoped custom agents under `.codex/agents/`, and multi-agent settings under `[agents]`. Execpolicy rules are intentionally shipped only as a user-reviewed example. See the official documentation for [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [configuration](https://learn.chatgpt.com/docs/config-file/config-reference), and [rules](https://learn.chatgpt.com/docs/agent-configuration/rules).

## Repository status

The `main` branch contains the shareable package. Proposed updates should pass a complete tree review, TOML validation, documentation-link check, sanitization scan, and diff review before they are committed or pushed.
