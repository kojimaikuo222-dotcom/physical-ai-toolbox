# Research Agenda

## R1 — Teleoperation is not automatically good training data

A robot can reproduce an operator's command while the data remains suboptimal for learning. Quantify jitter, correction, morphology mismatch, and operator learning effects before treating demonstrations as ground truth.

## R2 — Nominal DOF vs Effective DOF

Test whether additional DOF still adds task utility after accounting for controller complexity, demonstration budget, coupled joints, sensing, calibration, and policy sample efficiency.

## R3 — Intention may precede motion

EMG potentially contains useful pre-motion information. The important question is not classification accuracy alone but whether fused intent improves timing, false-trigger behavior, and task success.

## R4 — Human representation should survive hardware replacement

Camera, glove, XR, and future sensing should converge on source-neutral human representations before robot-specific mapping.

## R5 — Contact sensing must earn its complexity

Force/tactile sensing should be evaluated by task-level gains: slip reduction, fragile-object handling, insertion, in-hand manipulation, or policy robustness.

## R6 — Learning quality starts upstream of the model

ACT vs Diffusion vs VLA comparisons are only meaningful after demonstration quality, timing, calibration, and task protocol are controlled.
