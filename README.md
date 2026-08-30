# Physical AI Toolbox

**Human Intention × Robot Embodiment × Learning**

A **third-party independent personal research and integration toolbox** for connecting human signals and motion to dexterous hands, robot arms, humanoids, datasets, and robot-learning frameworks.

> This repository is not an official repository, certified integration, or support channel of any hardware vendor. Hardware brand/model names are used only to identify tested or documented compatibility.

## Why this repository exists

Physical AI often fails at the seams: a sensor has an SDK, a hand has another SDK, a robot has ROS 2, a paper has code, and a learning framework has its own dataset format. The difficult engineering work is frequently the **integration boundary**.

This toolbox focuses on those boundaries:

```text
INTENTION
EMG / EEG / Vision / Hand Pose
        ↓
REPRESENTATION
Human Motion / Intent
        ↓
ADAPTATION
Retargeting / ROS 2 / LeRobot
        ↓
EMBODIMENT
Dexterous Hand / Arm / Humanoid
        ↓
LEARNING
Dataset / ACT / Diffusion / VLA
```

The project deliberately prefers **thin adapters, reproducible Recipes, experiment logs, and benchmarks** over forks of large upstream projects.

## Start here

### I have a robot hand
1. Read [`embodiments/dexterous-hands/`](embodiments/dexterous-hands/).
2. Start with [`Recipe 001 — ROHand Basic Control`](recipes/001-rohand-basic-control/).
3. Add human hand input with [`Recipe 003`](recipes/003-human-hand-retargeting/).
4. Record learning data with [`Recipe 004`](recipes/004-lerobot-data-recording/).
5. Train a first policy with [`Recipe 005`](recipes/005-act-pick-and-place/).

### I have a human-interface sensor
1. Read [`intention/`](intention/).
2. Convert source-specific data into a vendor-neutral representation.
3. Start with [`Recipe 002 — EMG to Hand Gesture`](recipes/002-emg-to-hand-gesture/) for EMG.
4. Compare modalities under [`Multimodal Intent`](benchmarks/multimodal-intent/).

### I have a humanoid
1. Read [`adaptation/whole-body-retargeting/`](adaptation/whole-body-retargeting/).
2. Review [`ENGINEAI PM01`](embodiments/humanoids/engineai-pm01/) and [`Unitree G1`](embodiments/humanoids/unitree-g1/).
3. Start stationary with [`Recipe 006 — Whole Body + Hand`](recipes/006-whole-body-plus-hand/).

## What works today?

| Recipe | Hardware | Status | Evidence | Purpose |
|---|---|---|---|---|
| 001 | ROHand A002 / AP001 / AP002 | `EXPERIMENTAL` | hardware personally accessible/testable | safe baseline control contract |
| 002 | gForcePro+ + ROHand | `CONCEPT` | components accessible | EMG → intent → hand action |
| 003 | camera/glove + ROHand | `CONCEPT` | upstream retargeting available | human hand → robot hand |
| 004 | cameras + robot/hand state | `CONCEPT` | LeRobot plugin/data architecture available | multimodal recording |
| 005 | hand/arm setup | `CONCEPT` | LeRobot ACT available | imitation-learning benchmark |
| 006 | ENGINEAI PM01 / Unitree G1 + dexterous hand | `RESEARCH` | GMR upstream support; PM01 access | body + hand modular retargeting |

**Status is deliberately conservative.** `CONCEPT` does not mean broken; it means the complete Recipe has not yet been reproduced under this repository's protocol.

## Flagship research questions

1. **Effective DOF:** Does more nominal dexterous-hand DOF improve task utility under fixed data, time, and control budgets?
2. **Teleoperation data quality:** How much jitter, correction, and embodiment distortion does each data-collection method introduce?
3. **Human intention:** Can EMG improve the timing or reliability of intent detection before visible motion alone is sufficient?
4. **Retargeting:** Which representation best separates human morphology from robot morphology?
5. **Tactile/force value:** Which tasks measurably benefit from additional contact sensing?
6. **Policy transfer:** How much embodiment-specific data is required when moving the same task across hands or arms?

See [`docs/research-agenda.md`](docs/research-agenda.md) and [`docs/benchmark-method.md`](docs/benchmark-method.md).

## Repository map

- [`intention/`](intention/) — EMG, EEG, vision, hand pose, multimodal signals
- [`representation/`](representation/) — vendor-neutral hand/body/intent schemas
- [`adaptation/`](adaptation/) — LeRobot, ROS 2, retargeting, coordinate conventions
- [`embodiments/`](embodiments/) — hardware-specific integration notes
- [`learning/`](learning/) — datasets, ACT, Diffusion Policy, VLA notes
- [`recipes/`](recipes/) — reproducible end-to-end workflows
- [`benchmarks/`](benchmarks/) — comparison protocols
- [`experiments/`](experiments/) — dated experiment records, including negative results
- [`docs/`](docs/) — architecture, matrices, licensing, methodology

## Maturity language

| Label | Meaning |
|---|---|
| `STABLE-RECIPE` | reproduced multiple times on the specified hardware |
| `EXPERIMENTAL` | works in a constrained setup; interfaces/results may change |
| `RESEARCH` | exploratory integration or research reproduction |
| `CONCEPT` | designed but not yet executed under this repository protocol |

Evidence is tracked separately: `tested-by-me`, `partially-tested`, `upstream-documented`, `concept-only`.

## Upstream philosophy

This repository **references rather than copies** major upstream ecosystems such as LeRobot, ROS 2, ros2_control, MoveIt 2, dex-retargeting, LibEMG, GMR, cuRobo, ACT, and Diffusion Policy. See [`docs/ecosystem-map.md`](docs/ecosystem-map.md).

## Safety

Physical robots can cause injury or property damage. Every hardware Recipe must use conservative limits, an explicit enable step, and an independent stop mechanism. See [`docs/safety.md`](docs/safety.md).

## License

Original code in this repository is MIT licensed unless a file says otherwise. Dependencies, vendor SDKs, datasets, model weights, meshes, and trademarks remain under their respective terms. See [`docs/licensing-guide.md`](docs/licensing-guide.md).
