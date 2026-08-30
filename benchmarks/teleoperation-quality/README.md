# Teleoperation Data Quality

Compare acquisition methods by motion quality and downstream learnability, not visual impressiveness.

## Executable baseline metrics

`physical_ai_toolbox.metrics.trajectory` currently provides transparent baseline implementations of:

- path length;
- path-length ratio;
- RMS jerk for uniformly sampled trajectories;
- temporal jitter from timestamp intervals.

These metrics are intentionally simple and auditable. More sophisticated estimators can be added as separate methods rather than silently changing the definition.
