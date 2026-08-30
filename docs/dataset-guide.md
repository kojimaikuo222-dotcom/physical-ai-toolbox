# Dataset Guide

## Canonical namespaces

```text
observation.state
observation.images.<camera>
observation.hand_pose
observation.emg
observation.force
observation.tactile
action
task
timestamp
```

These names express semantics, not vendor register names.

## Session manifest

Every dataset session should record:

- exact hardware brand/model;
- public firmware/SDK version when visible;
- camera resolution/FPS;
- biosignal sensor placement and sampling rate;
- calibration identifier;
- task instruction;
- operator/session pseudonymous identifier where needed;
- aborted episodes and reasons;
- timestamp source per stream.

## Alignment rule

Keep native high-rate data. Derive aligned views as additional artifacts. Never destroy the native timing record simply to satisfy a camera-frequency training pipeline.

## Train/test leakage

For human-interface data, split by **session** and, when studying generalization, by **person**, not random windows from the same continuous recording.
