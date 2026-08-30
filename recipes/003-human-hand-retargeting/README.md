# Recipe 003 — Human Hand Retargeting

## Goal
Prove that camera and glove inputs can converge on the same `HandFrame` before robot-specific retargeting.

## Why It Matters
A device→robot mapping does not scale. A source-neutral human representation makes input devices and robot hands independently replaceable.

## Hardware
First output: ROHand A002/AP001/AP002. First input sources: camera hand pose and motion glove.

## Software
dex-retargeting as the initial optimizer.

## Architecture
`camera/glove → HandFrame → dex-retargeting → robot target → embodiment limiter/transport`

## Installation
Use Python 3.12 for the retargeting environment because current dex-retargeting packaging declares Python <3.13.

## Run
Calibrate source frame → canonical wrist/hand frame → robot frame before motion.

## Expected Result
Equivalent human gesture produces comparable robot fingertip geometry across repeated runs.

## Metrics
Fingertip position error, temporal jitter, end-to-end latency, joint-limit violations, task success, calibration time.

## Known Limitations
Human and robot morphology differ; joint-angle copying is not a valid default.

## Safety
Retargeting output is only a target. Hardware transport must independently enforce limits.

## Licenses and Upstream
dex-retargeting — MIT.

## Experiment Result
Not yet executed under this protocol.

## Next Experiment
Add a second hand embodiment or second input source before splitting into a standalone repository.
