# Recipe 005 — ACT Pick and Place

## Goal
Use a constrained pick-and-place task to establish an imitation-learning baseline before comparing more complex policy families.

## Why It Matters
Policy comparisons are meaningless if demonstration quality and task protocol are still changing.

## Hardware
Fixed workspace, one arm/hand configuration, one camera setup.

## Software
Use LeRobot's maintained policy path where possible; do not fork ACT merely to run the baseline.

## Architecture
`Recipe 004 dataset → ACT training → bounded inference → trial protocol`

## Installation
Pin the exact LeRobot commit/release and model configuration in each experiment.

## Run
Use 2–3 object start positions and one target zone. No language requirement in the first benchmark.

## Expected Result
At least 20 evaluation trials with a complete failure taxonomy.

## Metrics
Success rate, median completion time, interventions, demonstration count, training wall time, inference latency.

## Known Limitations
This benchmark isolates pipeline quality; it is not intended as a state-of-the-art leaderboard.

## Safety
Policy output passes through the same physical safety limits as teleoperation.

## Licenses and Upstream
LeRobot — Apache-2.0; cite ACT research/upstream as appropriate.

## Experiment Result
Not yet executed.

## Next Experiment
ACT vs Diffusion Policy with dataset and hardware held fixed.
