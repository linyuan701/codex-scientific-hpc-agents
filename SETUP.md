# Setup

## Prerequisites

- A current Codex client that supports project-scoped custom agents.
- A scientific repository in which project-level `.codex/` configuration is trusted.
- SSH and Slurm only if the target workflow uses an HPC system.

## Install the minimal package

Copy these paths into the root of the target repository:

```text
minimal/AGENTS.md                         -> <PROJECT_ROOT>/AGENTS.md
minimal/.codex/config.toml                -> <PROJECT_ROOT>/.codex/config.toml
minimal/.codex/agents/network-worker.toml -> <PROJECT_ROOT>/.codex/agents/network-worker.toml
```

## Install the full package

Copy `full/AGENTS.md` and the entire `full/.codex/` directory into `<PROJECT_ROOT>`.

If the target repository already contains instructions or agent profiles, merge intentionally. Do not overwrite existing scientific safeguards without review.

## Customize project policy

Replace placeholders and add only project-relevant scientific rules:

- `<USERNAME>`: scheduler/account identity when needed;
- `<HPC_HOST>`: SSH host alias;
- `<PROJECT_ROOT>`: local project root;
- `<REMOTE_PROJECT_ROOT>`: remote project root.

Document fixed scientific assumptions, immutable source locations, formal output locations, and explicit production boundaries in the target `AGENTS.md`. Keep credentials, tokens, private keys, real job IDs, and personal paths out of version control.

The included model names are working defaults, not design invariants. Change them to models available in your Codex environment while preserving role boundaries. A cheaper worker model is optional; contract quality and stopping behavior matter more than model asymmetry.

## Runtime permissions

The package does not install user-level runtime permissions. Review `permissions/default.rules.example`, replace placeholders locally, and copy only the rules you need to an active user or managed Codex rules layer.

Test positive and negative cases before relying on a rule:

```text
codex execpolicy check --pretty --rules <RULES_FILE> -- <COMMAND_AND_ARGUMENTS>
```

Codex `prefix_rule` entries match command prefixes. A match is not a scientific authorization. Keep patterns narrow and retain prompt decisions for commands whose impact depends on current context.

## Verify agent discovery

From `<PROJECT_ROOT>`:

```text
codex --ask-for-approval never "Summarize the active project instructions and available custom agents."
```

Confirm that:

- the root `AGENTS.md` is loaded;
- the expected custom agents are visible;
- the worker is workspace-write and specialists are read-only;
- the worker can describe the `NEEDS_MAIN_DECISION` return format;
- no local paths, hosts, usernames, job IDs, or credentials are committed.

## Recommended first exercise

Use a harmless local fixture and give the worker an execution contract that authorizes one small edit and one focused check. Then give it a deliberately incomplete contract and confirm it returns `NEEDS_MAIN_DECISION` to the main agent instead of asking the user.
