# Recipe 001 — ROHand Basic Control

## Goal

Establish a safe normalized logical command/state baseline before adding retargeting or learning. AP001 is the only v0.1 physical-verification target; A002 and AP002 remain profile-defined and hardware-pending.

## Why It Matters

Every later experiment is invalid if actuator order, direction, range, timing, or recovery behavior is ambiguous.

## Hardware

Architecture profiles exist for ROHand A002, AP001, and AP002. Only the exact AP001 setup that completes the approved physical procedure may become `hardware-verified`.

## Software

The optional backend uses the public OHand Serial SDK at the pinned revision. The toolbox does not reimplement proprietary transport or protocol logic.

## Architecture

`normalized logical target → safety limiter → thin OHand SDK adapter → state log`

USB-RS485 is the electrical/transport layer only; it does not imply Modbus. CAN and ROS 2 backends are deferred.

## Installation

The base package has no hardware dependency. Install the optional `rohand` extra only when preparing a later approved hardware run. The public SDK revision and upstream-declared BSD-3-Clause license are recorded in `recipe.yaml`.

## Run

Run the software-only dry-run first. Serial discovery may list metadata, presents macOS `/dev/cu.*` candidates first, and never auto-selects a port. No port is opened by import, configuration, discovery, or dry-run.

The future physical sequence requires explicit port confirmation, read-only identity/version calls, a state read, replay of reported `target_pos` for the first no-displacement write, and only then a 0.01 normalized logical movement on the confirmed index actuator.

## Expected Result

Software tests pass without physical access. A future AP001 run records state feedback and communication errors while respecting command and step limits.

## Metrics

Cycle success rate, communication errors, action-limit violations, and command/state latency when measurable.

## Known Limitations

No cross-model feature parity is assumed. A002 and AP002 are not hardware-verified in v0.1. Force, tactile, current, velocity, and health semantics are out of scope.

## Safety

Explicit enable, independent physical stop, 20 Hz initial command-rate cap, 0.05 normalized logical step cap, 0.01 first movement, and hold-stop behavior.

## Licenses and Upstream

Public upstream: `oymotion/ohand_serial_sdk_python`, revision `2e95b77dbe7a9d1a2ef8d9f3d0838025f0384e02`, BSD-3-Clause declared in upstream package metadata.

## Experiment Result

Pending AP001 physical verification; no hardware command has been issued by this implementation.

## Next Experiment

After AP001 verification and review, use the same baseline under hand-retargeting input.
