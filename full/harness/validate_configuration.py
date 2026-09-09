"""Static consistency audit for the full-package role metadata.

This script intentionally does not dispatch agents or evaluate task semantics.
"""

from __future__ import annotations

import json
import tomllib
from pathlib import Path


HERE = Path(__file__).resolve().parent
FULL_ROOT = HERE.parent
REPO_ROOT = FULL_ROOT.parent
AGENT_DIR = FULL_ROOT / ".codex" / "agents"


def load_json(name: str) -> dict:
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> int:
    registry = load_json("agent_registry.json")
    routing = load_json("routing_expectations.json")
    roles = registry.get("roles", {})
    routing_roles = routing.get("roles", {})

    profile_roles = {path.stem for path in AGENT_DIR.glob("*.toml")}
    if set(roles) != profile_roles:
        fail(f"registry roles {sorted(roles)} do not match profiles {sorted(profile_roles)}")
    if set(roles) != set(routing_roles):
        fail("registry and routing role sets differ")
    if registry.get("role_aliases") != routing.get("role_aliases"):
        fail("registry and routing aliases differ")

    for alias, canonical in registry["role_aliases"].items():
        if canonical not in roles:
            fail(f"alias {alias!r} targets unknown role {canonical!r}")

    instructions = (FULL_ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for role, specification in roles.items():
        profile = AGENT_DIR / specification["profile"]
        if not profile.is_file():
            fail(f"missing profile for {role}: {profile.name}")
        with profile.open("rb") as handle:
            config = tomllib.load(handle)
        if config.get("name") != role:
            fail(f"profile {profile.name} does not declare {role}")
        if config.get("sandbox_mode") != specification["sandbox_mode"]:
            fail(f"profile {profile.name} has an unexpected sandbox mode")
        if f"`{role}`" not in instructions:
            fail(f"full/AGENTS.md does not document {role}")
        if not specification.get("context_boundary"):
            fail(f"registry lacks a context boundary for {role}")
        if routing_roles[role].get("context_boundary") != specification["context_boundary"]:
            fail(f"routing context boundary differs for {role}")

    regression = (HERE / "DELEGATION_RUNTIME_REGRESSION.md").read_text(encoding="utf-8")
    for role in ("project-historian", "network-worker", "network-methodologist"):
        if f"`{role}`" not in regression:
            fail(f"runtime regression contract lacks {role}")
    if "Main may handle directly" not in regression:
        fail("runtime regression contract lacks the Main-direct scenario")

    if not (REPO_ROOT / "README.md").is_file():
        fail("package root is incomplete")
    print("PASS: full-package role registry, routing expectations, aliases, profiles, and documented scenarios agree")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
