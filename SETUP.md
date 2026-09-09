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

Copy the contents of `full/` into `<PROJECT_ROOT>`. This includes `AGENTS.md`, `.codex/`, and generic state templates under `docs/` and `manifests/`.

The templates are intentionally empty of scientific state. Customize `docs/PHASE_PLAN.md` for the project's dependency DAG and seven-field phase contracts. Initialize `docs/PROJECT_STATE.md`, `docs/DECISION_LOG.md`, and `manifests/RUN_LEDGER.tsv` only with accepted project facts.

If persistent canonical state is unnecessary, use `minimal/`. Alternatively, remove the historian profile and state templates from a tailored full installation after reviewing the remaining role references.

If the target repository already contains instructions or agent profiles, merge intentionally. Do not overwrite existing scientific safeguards without review.

## Customize project policy

Replace placeholders and add only project-relevant scientific rules:

- `<USERNAME>`: scheduler/account identity when needed;
- `<HPC_HOST>`: SSH host alias;
- `<PROJECT_ROOT>`: local project root;
- `<REMOTE_PROJECT_ROOT>`: remote project root.
- `<JOB_ID>`: scheduler job reference recorded only for a material run.
- `<WORK_UNIT>` and `<TASK_ID>`: manifest-derived task identity.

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
- the worker and historian are workspace-write, while curator, methodologist, and reviewer are read-only;
- historian project instructions scope writes to `docs/PROJECT_STATE.md`, `docs/DECISION_LOG.md`, and `manifests/RUN_LEDGER.tsv`; `workspace-write` itself is not a file-specific access-control boundary;
- the worker can describe the `NEEDS_MAIN_DECISION` return format;
- no local paths, hosts, usernames, job IDs, or credentials are committed.

## Verify routing metadata (full package)

The optional `full/harness/` directory is a static consistency audit and a documented runtime-regression contract. It does not dispatch agents or enforce scientific workflow decisions.

From the package repository, run:

```text
python full/harness/validate_configuration.py
python -m unittest discover -s full/harness/tests -v
```

These checks confirm that the registered specialist names, profile files, sandbox declarations, role aliases, routing expectations, context boundaries, and documented scenarios agree. They do not claim to execute or semantically enforce Codex delegation at runtime. Review the instructions and run the scenarios in `full/harness/DELEGATION_RUNTIME_REGRESSION.md` in your own Codex environment.

## Recommended first exercise

Use a harmless local fixture and give the worker an execution contract that authorizes one small edit and one focused check. Then give it a deliberately incomplete contract and confirm it returns `NEEDS_MAIN_DECISION` to the main agent instead of asking the user.

For the full package, also test a material checkpoint contract against placeholder state files. Confirm the historian returns `CHECKPOINT_WRITTEN`, `NO_CHECKPOINT_NEEDED`, or `NEEDS_MAIN_DECISION` and never edits agent configuration or scientific files.
