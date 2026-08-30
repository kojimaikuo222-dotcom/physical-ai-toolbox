# Ecosystem Map

This toolbox should add integration evidence, not duplicate upstream code.

| Upstream | Solves | Toolbox adds | Do not duplicate |
|---|---|---|---|
| LeRobot | plugins, recording, datasets, policies | third-party hardware/sensor Recipes; multimodal manifests | LeRobot core/policy implementations |
| ROS Physical AI Demos | ROS 2 simulation/hardware Record→Train→Deploy reference | human-intention and dexterous-hand focus | generic ROS 2 learning pipeline |
| ROBOTIS Physical AI Tools | ROS 2 + LeRobot interface for its platforms | cross-embodiment research protocols | platform framework |
| dex-retargeting | robot-hand retargeting optimizer | source-neutral HandFrame; hardware configs; latency/error experiments | optimization engine |
| LibEMG | EMG processing and myoelectric-control tooling | intent abstraction; robot action gating; multimodal benchmark | EMG toolbox |
| GMR | human-to-humanoid full-body retargeting | synchronize body retargeting with independent hand retargeting | GMR solver/robot assets |
| ros2_control | standard robot hardware/control interface | document/adapt third-party hardware paths | controller framework |
| MoveIt2 | manipulation/motion planning | compare planning/learning integration where useful | planner stack |
| cuRobo | accelerated kinematics/collision/motion | optional high-DOF backend experiments | core CUDA planner |
| ACT / Diffusion Policy | imitation-learning algorithms | task/data-quality benchmarks | algorithm forks |

## Differentiation

The distinctive research surface is:

- **human intention** rather than only teleoperation;
- **human-hand representation and retargeting** rather than one hardware mapping;
- **data-quality measurement** rather than “a demo worked”;
- **Effective DOF** rather than marketing DOF;
- **multimodal synchronized datasets** rather than camera + action only;
- **field notes from real hardware integration** rather than an “awesome list”.
