# Static role-routing audit

This directory is a lightweight configuration and documentation aid for the full package. It checks that the registered roles, custom-agent profiles, routing expectations, aliases, and declared context boundaries agree.

It is not a dispatcher, workflow engine, task queue, retry controller, or runtime permission layer. The package does not claim that these static checks can semantically enforce a Codex delegation decision.

Run the static audit and its tests from the package root:

```text
python full/harness/validate_configuration.py
python -m unittest discover -s full/harness/tests -v
```

Use `DELEGATION_RUNTIME_REGRESSION.md` as a manual behavioral check in the target Codex environment. Review model choices, project instructions, and runtime permissions before adopting the package.

`CONTEXT_CONSTRUCTION.md` defines the narrow context contract used by the audit metadata; it deliberately avoids broad historical-chat recovery.
