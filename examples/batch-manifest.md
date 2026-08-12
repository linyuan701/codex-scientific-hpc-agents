# Phase-specific batch manifest

Use one manifest for the current phase or batch. Its row count comes from the actual eligible task set.

```tsv
task_id	work_unit	variant	input	parameter_set	status	job_id	output	blocker
<TASK_ID>	<WORK_UNIT>	<VARIANT>	<INPUT_ARTIFACT>	<PARAMETER_SET>	ELIGIBLE	<NOT_SUBMITTED_OR_JOB_ID>	<OUTPUT_ARTIFACT>	<NONE_OR_BLOCKER>
```

Project-specific manifests may replace `work_unit` with a tissue, chromosome, cohort, dataset, phenotype, or other natural unit. `variant` may represent a species, method, replicate, parameterization, or another project-specific dimension. Neither field implies a biological schema.

Recommended project states are `WAITING`, `ELIGIBLE`, `RUNNING`, `READY`, and `BLOCKED`. Keep them distinct from scheduler states: scheduler `COMPLETED` does not imply project `READY` until Main accepts the output contract.

Main selects the eligible rows. Worker executes only the authorized selection. Homogeneous rows may use a Slurm array with bounds derived from those rows; heterogeneous tasks should not be forced into one array.
