# Architecture

## Two orthogonal views

The toolbox deliberately uses two views at the same time.

### Conceptual layers

`Intention → Representation → Adaptation → Embodiment → Learning`

This keeps interfaces clean. Human data is not allowed to become hardware-register-shaped too early; robot-specific transport is not allowed to leak into human representation.

### Executable Recipes

Real experiments cross several layers. Therefore executable work is organized as numbered Recipes. A Recipe is the unit a visitor can reproduce; a layer is the unit an engineer can reason about.

## Boundary rule

A module should answer one question:

- **Intention:** What signal might describe what a person wants to do?
- **Representation:** In what source-neutral structure do we express it?
- **Adaptation:** How is one representation mapped into another embodiment/framework?
- **Embodiment:** What exact hardware model is receiving/producing data?
- **Learning:** How are demonstrations converted into a policy and evaluated?

## Time is a first-class interface

Every sensor/robot stream should preserve:

1. native timestamp when available;
2. monotonic host timestamp;
3. sample rate;
4. dropped sample/frame count.

Do not silently resample high-frequency biosignals or tactile data to camera rate.
