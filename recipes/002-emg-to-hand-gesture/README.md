# Recipe 002 — EMG to Hand Gesture

## Goal
Test a deliberately simple four-state EMG intent controller: `rest`, `open`, `close`, `pinch`.

## Why It Matters
The relevant question is not “can EMG classify gestures?” but whether inferred intent can improve reliable human-to-robot interaction under real timing and false-trigger constraints.

## Hardware
gForcePro+ 8-channel EMG as the first source candidate; ROHand A002/AP001/AP002 as first output embodiments.

## Software
LibEMG for EMG processing; source-specific acquisition remains behind an adapter.

## Architecture
`EMG → preprocessing/LibEMG → classifier → DiscreteIntent → action mapper → safety limiter → hand`

## Installation
Use a separate acquisition adapter and record raw timestamps/sample rate.

## Run
Initial experimental defaults: 200 ms window, 50 ms increment, confidence threshold 0.70, two consecutive confirmations, mandatory rest state.

## Expected Result
A stable online controller that can be quantitatively evaluated; not necessarily a deep-learning model.

## Metrics
Balanced accuracy, false triggers/minute, intent-to-action latency, session-to-session degradation, task completion rate.

## Known Limitations
EMG electrode placement and session variability can dominate model choice.

## Safety
A single classifier output must never directly command unrestricted motors.

## Licenses and Upstream
LibEMG — MIT. Acquisition SDK terms must be recorded separately.

## Experiment Result
Not yet executed under this protocol.

## Next Experiment
Compare pose-only vs EMG-only vs EMG+pose.
