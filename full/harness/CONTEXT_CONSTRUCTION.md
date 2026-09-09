# Contract-scoped context construction

Build a specialist context from the current delegated contract and only the evidence necessary for that role. Do not recover or inject broad historical chat as a prerequisite for delegation.

For a task specialist, include only:

1. role and bounded objective;
2. authorized scope, inputs, outputs, commands, and fixed decisions;
3. required validation and stop conditions;
4. current task state or authorized manifest selection; and
5. the concrete evidence needed to complete or review that task.

For `project-historian`, include only the previous canonical checkpoint and an accepted delta. The historian does not receive a project transcript, infer a decision, or reconstruct unaccepted history.

The boundaries are duplicated in `agent_registry.json` and `routing_expectations.json` so `validate_configuration.py` can detect drift. This is a context contract for human review and manual runtime regression, not a prompt builder, dispatcher, or workflow engine.
