# Safety

## Default physical-hardware rules

- use the lowest practical speed/force during first integration;
- keep an independent stop mechanism reachable;
- require explicit enable before actuator commands;
- clamp command increments;
- validate joint limits before transport;
- never rely on an ML policy as the sole safety layer;
- test transformations and sign conventions without load before task execution;
- do not run whole-body walking manipulation as an initial integration test.

## Human-interface control

EMG/vision/gesture inference must pass through a state machine and safety limiter. A single noisy prediction must not map directly to an unrestricted motor command.
