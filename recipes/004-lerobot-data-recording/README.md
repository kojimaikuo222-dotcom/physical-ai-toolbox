# Recipe 004 — LeRobot Data Recording

## Goal
Create a multimodal dataset contract around LeRobot-compatible recording while preserving native high-rate streams.

## Why It Matters
A model cannot repair missing timestamps, ambiguous calibration, or silently downsampled human/tactile signals.

## Hardware
Any exact hardware model documented in the session manifest.

## Software
LeRobot; future third-party robot/camera/teleoperator plugins where appropriate.

## Architecture
`camera + robot state/action + optional HandFrame/EMG/force/tactile → synchronized manifest + dataset`

## Installation
Keep optional sensor acquisition in separate adapters.

## Run
Record native timestamps plus monotonic host timestamps for each stream.

## Expected Result
Episodes can be replayed/inspected with stream provenance and dropped-sample counts intact.

## Metrics
Dropped samples/frames, timestamp skew, episode completeness, aborted episode rate.

## Known Limitations
A single unified file format may be inappropriate for every high-frequency raw stream; preserve raw sidecars when needed.

## Safety
Recording does not bypass physical safety limits.

## Licenses and Upstream
LeRobot — Apache-2.0. Record dataset/model licenses separately.

## Experiment Result
Not yet executed.

## Next Experiment
Train ACT on a constrained pick-and-place task.
