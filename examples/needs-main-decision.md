# `NEEDS_MAIN_DECISION` routing

## Purpose

`NEEDS_MAIN_DECISION` is a structured handoff from a subagent to the main agent when the next workflow action requires a choice not fixed by the execution contract.

It prevents two failure modes:

- a subagent silently making a scientific, methodological, resource, or scope decision;
- a subagent asking the user to repeat an authorization or make an ordinary continuation choice that the main agent can resolve.

## Required format

```text
NEEDS_MAIN_DECISION
Evidence: <concise observed facts>
Unresolved choice: <one decision>
Why the contract is insufficient: <missing authority or fixed value>
```

Do not include a user-facing question in the subagent return.

## Main-agent response

The main agent checks, in order:

1. Does the current contract already answer the choice?
2. Do the user's existing instructions or project policy answer it?
3. Can the main agent determine it from already-authorized evidence without expanding scope?
4. Is it genuinely a new user-owned decision?

For cases 1 through 3, the main agent decides and sends a revised or continued contract. Only case 4 is routed to the user.

## Example: main agent can resolve

```text
NEEDS_MAIN_DECISION
Evidence: The target output directory already exists and contains a completed smoke-test artifact.
Unresolved choice: Overwrite, resume, or create a new run directory.
Why the contract is insufficient: The contract forbids overwrite and does not name a run ID.
```

If project policy requires immutable outputs, the main agent selects a new run ID and continues without asking the user.

## Example: user-owned decision

```text
NEEDS_MAIN_DECISION
Evidence: Two scientifically defensible normalization strategies produce different feature universes.
Unresolved choice: Which strategy defines the primary analysis.
Why the contract is insufficient: No primary strategy or decision criterion is authorized.
```

The main agent summarizes the tradeoff and asks the user because this is a new scientific decision.

## Runtime approval exception

A Codex sandbox, network, filesystem, or command approval prompt is not a `NEEDS_MAIN_DECISION`. Runtime approvals are enforced by Codex and may appear during an authorized contract. Subagents must comply with them; project instructions cannot suppress them.
