# Recipe 006 — Whole Body + Hand

## Goal
Demonstrate that body retargeting and hand retargeting can be independent modules with synchronized time and independent safety gates.

## Why It Matters
A monolithic teleoperation pipeline makes it difficult to replace the hand, body solver, or human input source independently.

## Hardware
Initial research targets: ENGINEAI PM01 and Unitree G1; exact executed hardware must be stated per experiment.

## Software
GMR for body retargeting; dex-retargeting or equivalent for hand retargeting.

## Architecture
```text
Human
├── body pose → GMR → humanoid body target
└── HandFrame → hand retargeting → dexterous-hand target
```

## Installation
Keep body and hand environments separable if dependency constraints conflict.

## Run
First experiment is stationary: upper body/arms + dexterous hand for a 30-second synchronized sequence.

## Expected Result
No joint-limit violation, logged body/hand latency and jitter, independent pause/stop paths.

## Metrics
Synchronized duration, latency, jitter, limit violations, safety aborts.

## Known Limitations
No walking manipulation in the first experiment.

## Safety
Independent safety gates; stationary base; low-speed targets.

## Licenses and Upstream
GMR — MIT; dex-retargeting — MIT.

## Experiment Result
Research design only until executed under this protocol.

## Next Experiment
Introduce a simple reach-and-grasp while the base remains stationary.
