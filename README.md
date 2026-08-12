# Codex Scientific HPC Agents

A reusable, project-scoped Codex multi-agent design for scientific workflows on local and Slurm-based HPC systems.

The design keeps scientific judgment in the main agent, delegates bounded implementation to a contract-driven worker, supports read-only remote inspection, and routes uncovered decisions back to the main agent with `NEEDS_MAIN_DECISION`.

## Choose a package

- `minimal/`: main scientific/orchestration agent plus one execution worker.
- `full/`: adds a read-only SSH/data curator and optional methodologist and reviewer roles.

Copy one package's `AGENTS.md` and `.codex/` directory into the root of the scientific repository you want Codex to work in. Review every instruction and model choice before use.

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
5. A subagent never asks the user for ordinary continuation or workflow decisions. It returns a structured `NEEDS_MAIN_DECISION` to the main agent.
6. The main agent resolves already-authorized choices itself and asks the user only for genuinely new user-owned decisions.
7. Slurm submission is non-blocking: submit once when authorized, report the job reference, and return. Do not sleep or poll in a loop.

See [AGENT_DESIGN.md](AGENT_DESIGN.md) for the architecture and [SETUP.md](SETUP.md) for installation.

## Safety defaults

- Source data and historical results are read-only unless a contract explicitly says otherwise.
- New or materially changed workflows receive preflight appropriate to the change before first production use.
- A demonstrated local fix in an established workflow is validated only on the affected path unless it changes an interface or execution contract.
- No automatic Slurm retry, resubmission, partition switch, or resource escalation.
- Runtime approvals remain active even when project instructions authorize a workflow action.
- Environment-specific values use placeholders such as `<USERNAME>`, `<HPC_HOST>`, `<PROJECT_ROOT>`, and `<REMOTE_PROJECT_ROOT>`.

## Documentation basis

The file layout follows current official Codex support for repository-level `AGENTS.md`, project-scoped custom agents under `.codex/agents/`, and multi-agent settings under `[agents]`. Execpolicy rules are intentionally shipped only as a user-reviewed example. See the official documentation for [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents), [configuration](https://learn.chatgpt.com/docs/config-file/config-reference), and [rules](https://learn.chatgpt.com/docs/agent-configuration/rules).

## Publication status

This working tree is prepared for review. Git initialization and GitHub publication should occur only after a complete tree review, sanitization scan, and content/diff review.
