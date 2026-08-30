# Recipe 001 — ROHand Basic Control

## Goal
Establish a safe normalized command/state baseline before adding retargeting or learning.

## Why It Matters
Every later experiment is invalid if joint order, direction, range, timing, or recovery behavior is ambiguous.

## Hardware
ROHand A002, AP001, or AP002. Verify each model independently.

## Software
Use a publicly available vendor interface. This repository does not reimplement proprietary transport.

## Architecture
`normalized target → limiter → public hardware interface → state log`

## Installation
Select and document the public interface before enabling hardware transport.

## Run
First test normalization without hardware. Then enable one hand at conservative speed.

## Expected Result
50 open/close cycles without command-limit violation; communication errors are logged; state feedback is recorded when available.

## Metrics
Cycle success rate, communication errors, action-limit violations, command/state latency when measurable.

## Known Limitations
No cross-model feature parity is assumed.

## Safety
Explicit enable, independent stop, 20 Hz initial command-rate cap, normalized step cap 0.05.

## Licenses and Upstream
Document the exact public SDK/interface selected for the run.

## Experiment Result
Pending repository-protocol execution.

## Next Experiment
Use the same baseline under hand-retargeting input.
