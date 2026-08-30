# Benchmark Method

## General rules

Comparative claims must report:

- number of trials `N`;
- hardware/software versions;
- excluded trials and reasons;
- central tendency and dispersion;
- fixed vs randomized task factors;
- safety aborts separately from ordinary failures.

## Benchmark A — Teleoperation Data Quality

**Question:** Which demonstration method creates the most learnable and repeatable task data?

Candidate conditions:
- direct leader/follower;
- VR/XR;
- camera hand-pose retargeting;
- motion-glove retargeting;
- post-hoc conversion from unconstrained human demonstration.

Metrics:
- task success;
- completion time;
- path-length ratio;
- jerk/smoothness;
- correction/reversal count;
- temporal jitter;
- demonstration-to-demonstration variance;
- downstream policy success after a fixed demonstration budget.

## Benchmark B — Effective DOF

**Primary hypothesis:** More nominal DOF does not guarantee higher task utility under fixed data, control, and time budgets.

Record for every condition:
- nominal DOF;
- independently controllable dimensions;
- mechanical/software coupling;
- sensing available;
- task;
- demonstration count;
- calibration burden;
- policy/control complexity;
- task success and failure modes.

## Benchmark C — Multimodal Intent

Conditions:
- pose only;
- EMG only;
- EMG + pose.

Metrics:
- earliest reliable intent detection time;
- false triggers/minute;
- missed intent rate;
- action success;
- cross-session degradation;
- user effort where measurable.
