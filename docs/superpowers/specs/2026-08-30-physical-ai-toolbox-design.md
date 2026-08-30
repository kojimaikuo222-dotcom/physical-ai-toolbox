# Physical AI Toolbox v0.1 — Design Specification

**Owner:** Kojima Ikuo  
**Repository concept:** `physical-ai-toolbox`  
**Date:** 2026-08-30  
**Status:** Design candidate for review

## 1. Purpose

`physical-ai-toolbox` is a **third-party, independent personal integration and research repository** for practical Physical AI and Human–Machine Symbiosis experiments.

It is intentionally vendor-neutral at the repository level. Company names should generally be avoided in positioning, architecture, disclaimers, and project descriptions. Hardware brands and model names may be used where they are technically necessary to document compatibility, reproduce an experiment, or identify a tested embodiment.

It is **not**:

- an official repository of any hardware vendor;
- a replacement for vendor SDKs, firmware, ROS packages, or hardware support;
- a fork collection of large upstream AI/robotics projects;
- a claim of official support for any third-party robot or device.

It is intended to answer a practical engineering question:

> How can human intention, human motion, sensors, robot hands, robot arms, humanoids, datasets, and robot-learning frameworks be connected into reproducible working systems?

The repository should prioritize **integration recipes, adapters, experiments, benchmarks, and engineering notes** over reimplementing algorithms.

---

## 2. Positioning


### Naming policy

- Use **third-party**, **independent**, **personal research**, or **community integration** for repository identity.
- Do **not** use specific company names in the repository's top-level positioning unless required for attribution or licensing.
- Do use hardware **brand + model** when documenting compatibility, such as `ROHand AP002`, `ENGINEAI PM01`, `Unitree G1`, `OpenArm`, `AUBO`, or `Realman`.
- When a software SDK or repository is vendor-owned, link to the official upstream source, but describe the toolbox itself as a third-party integration layer.
- Never imply endorsement, partnership, certification, or official support unless explicitly documented by the relevant party.

### Core theme

**Human → Intention → Representation → Adaptation → Embodiment → Learning**

### Five-layer model

1. **INTENTION**  
   EMG / EEG / vision / hand pose / voice / multimodal signals

2. **REPRESENTATION**  
   human hand model / body pose / intent labels / continuous intent / task state

3. **ADAPTATION**  
   retargeting / LeRobot adapters / ROS2 bridges / coordinate conversion / calibration

4. **EMBODIMENT**  
   dexterous hands / robot arms / humanoids / mobile manipulators

5. **LEARNING**  
   dataset / imitation learning / ACT / diffusion policies / VLA / evaluation

### Personal contribution boundary

The repository owns:

- integration code;
- adapter examples;
- configuration;
- reproducible recipes;
- experiment logs;
- comparison methodology;
- benchmark scripts where licensing permits;
- architecture and engineering notes.

It does not own:

- vendor firmware;
- vendor protocols;
- official product definitions;
- official driver maintenance;
- upstream algorithms;
- proprietary internal documentation.

---

## 3. Repository structure

```text
physical-ai-toolbox/
│
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── DISCLAIMER.md
├── CITATION.cff
│
├── docs/
│   ├── architecture.md
│   ├── ecosystem-map.md
│   ├── hardware-matrix.md
│   ├── software-matrix.md
│   ├── dataset-guide.md
│   ├── licensing-guide.md
│   └── glossary.md
│
├── intention/
│   ├── emg/
│   ├── eeg/
│   ├── vision/
│   ├── hand-pose/
│   └── multimodal/
│
├── representation/
│   ├── human-hand/
│   ├── body-pose/
│   └── intent-schema/
│
├── adaptation/
│   ├── lerobot/
│   ├── ros2/
│   ├── hand-retargeting/
│   ├── whole-body-retargeting/
│   └── coordinate-conventions/
│
├── embodiments/
│   ├── dexterous-hands/
│   │   └── rohand/
│   ├── robot-arms/
│   │   ├── openarm/
│   │   ├── aubo/
│   │   └── realman/
│   └── humanoids/
│       ├── engineai-pm01/
│       └── unitree-g1/
│
├── learning/
│   ├── lerobot-dataset/
│   ├── act/
│   ├── diffusion-policy/
│   └── vla/
│
├── recipes/
│   ├── 001-rohand-basic-control/
│   ├── 002-emg-to-hand-gesture/
│   ├── 003-human-hand-retargeting/
│   ├── 004-lerobot-data-recording/
│   ├── 005-act-pick-and-place/
│   └── 006-whole-body-plus-hand/
│
├── benchmarks/
│   ├── teleoperation-quality/
│   ├── effective-dof/
│   ├── grasping/
│   └── policy-comparison/
│
├── experiments/
│   ├── README.md
│   └── YYYY-MM-DD-experiment-name/
│
└── scripts/
    ├── environment-check/
    ├── data-conversion/
    └── visualization/
```

---

## 4. Homepage information architecture

The repository README should be designed as a **navigation console**, not a long article.

### Hero

**Physical AI Toolbox**  
*Human Intention × Robot Embodiment × Learning*

One sentence:

> Practical adapters, integration recipes, experiments, and benchmarks for connecting human intention and motion to dexterous hands, robot arms, humanoids, and robot-learning frameworks.

Badges should be limited to useful status signals:

- Python
- ROS2
- LeRobot
- Research / Experimental
- License

### Section A — What this repository is

Three short statements:

- Vendor-neutral personal research and engineering workspace.
- Reuses public SDKs and upstream open-source projects instead of replacing them.
- Focuses on reproducibility: hardware → data → policy → robot.

### Section B — Architecture

Display the five-layer chain:

```text
INTENTION
EMG / EEG / Vision / Hand Pose
        ↓
REPRESENTATION
Human Motion / Intent
        ↓
ADAPTATION
Retargeting / ROS2 / LeRobot
        ↓
EMBODIMENT
Hand / Arm / Humanoid
        ↓
LEARNING
Dataset / ACT / Diffusion / VLA
```

### Section C — Start here

Offer three user paths:

#### I have a robot hand
Start with:
1. basic control;
2. hand retargeting;
3. LeRobot recording;
4. imitation learning.

#### I have a human-interface sensor
Start with:
1. EMG / hand-pose acquisition;
2. intent representation;
3. robot mapping;
4. closed-loop control.

#### I have a humanoid
Start with:
1. whole-body retargeting;
2. hand integration;
3. synchronized recording;
4. learning / evaluation.

### Section D — Working recipes

Use a maturity table:

| Recipe | Input | Output | Stack | Status |
|---|---|---|---|---|
| 001 | Python command | ROHand motion | public SDK | Stable example |
| 002 | EMG | hand gesture | gForce + LibEMG | Experimental |
| 003 | hand pose | robot-hand joints | dex-retargeting | Experimental |
| 004 | cameras + robot state | dataset | LeRobot | Planned |
| 005 | demonstration dataset | learned policy | ACT / LeRobot | Planned |
| 006 | human body + hand | humanoid + hand | GMR + retargeting | Research |

### Section E — Hardware lab

A compatibility matrix should distinguish:

- **Tested by me**
- **Partially tested**
- **Documented upstream**
- **Concept only**

Never label something “supported” unless it is actually maintained as support.

### Section F — Research questions

The homepage should expose the questions behind the engineering:

1. Is higher dexterous-hand DOF always useful?
2. How much task-relevant information is lost in gripper-based teleoperation?
3. How should human-hand motion be mapped across different robot embodiments?
4. Can EMG provide intent information before visible motion?
5. Which data-collection method produces more useful imitation-learning data?
6. What is the contribution of tactile/force feedback to manipulation success?
7. How much embodiment-specific data is really required for policy transfer?

This makes the repository a research program rather than a demo dump.

---

## 5. Recipe standard

Every recipe must have the same structure:

```text
recipes/NNN-name/
├── README.md
├── requirements.txt or pyproject.toml
├── config/
├── src/
├── assets/
└── results/
```

Every recipe README must contain:

1. **Goal**
2. **Why it matters**
3. **Hardware**
4. **Software**
5. **Architecture**
6. **Installation**
7. **Run**
8. **Expected result**
9. **Known limitations**
10. **Safety**
11. **License / upstream dependencies**
12. **Experiment result**
13. **Next experiment**

A recipe should not be merged into the main branch unless another person could understand what success looks like without asking the author.

---

## 6. First six recipes

### Recipe 001 — ROHand Basic Control

Purpose:
- verify the public control path;
- establish coordinate, joint-name, unit, and range conventions;
- create a reusable baseline for later recipes.

The repository must rely on publicly available vendor interfaces and clearly state that it is not an official driver.

### Recipe 002 — EMG to Hand Gesture

Pipeline:

```text
EMG
 ↓
public acquisition interface
 ↓
preprocessing / LibEMG
 ↓
gesture classification
 ↓
generic hand action
 ↓
ROHand adapter
```

Initial target:
- open;
- close;
- pinch;
- point;
- OK or another reliably separable gesture.

Do not optimize for model complexity. Optimize for measurable latency, repeatability, and false-trigger rate.

### Recipe 003 — Human Hand Retargeting

Pipeline:

```text
camera / glove
 ↓
human hand representation
 ↓
dex-retargeting
 ↓
robot embodiment adapter
 ↓
ROHand
```

The internal representation must remain vendor-neutral so that another hand can be added later.

### Recipe 004 — LeRobot Data Recording

Pipeline:

```text
camera
robot state
hand state
optional EMG / force / tactile
        ↓
LeRobotDataset-compatible recording
```

Primary goal:
create a clean dataset schema before training large policies.

### Recipe 005 — ACT Pick and Place

Compare:

- teleoperated demonstrations;
- retargeted human demonstrations where feasible;
- learned ACT policy.

Report:
- success rate;
- execution time;
- intervention rate;
- number of demonstrations;
- failure categories.

### Recipe 006 — Whole Body + Hand

Pipeline:

```text
Human
├── body → GMR → PM01 / G1
└── hand → hand-retargeting → dexterous hand
```

Purpose:
demonstrate that whole-body retargeting and hand retargeting are separable modules.

This remains a research recipe until repeatability is demonstrated.

---

## 7. Adapter architecture

Adapters should be deliberately thin.

### Generic hand interface

Conceptually:

```python
class DexterousHand:
    def connect(self): ...
    def disconnect(self): ...
    def get_state(self): ...
    def send_joint_targets(self, targets): ...
    def send_grasp(self, grasp): ...
```

The actual implementation should not be finalized until the first working recipe validates the required state/action surface.

### Human-hand representation

Do not bind the internal representation directly to MediaPipe, a glove, or ROHand.

Candidate representation:

```text
timestamp
wrist_pose
keypoints_3d
joint_angles
confidence
source
```

### Intent representation

Keep discrete and continuous intent separate:

```text
DiscreteIntent
- label
- confidence
- timestamp

ContinuousIntent
- vector
- confidence
- timestamp
- semantic_definition
```

---

## 8. Experiment discipline

Every experiment folder should record:

```text
date
goal
hypothesis
hardware
software versions
configuration
dataset
procedure
metrics
result
failure cases
conclusion
next step
```

Negative results should remain public when legally and commercially appropriate.

The value of the repository should come partly from showing **what did not work and why**.

---

## 9. Benchmark program

### A. Teleoperation Data Quality

Compare:
- direct leader/follower;
- VR;
- hand pose retargeting;
- human demonstration converted post-hoc.

Metrics:
- path smoothness;
- jitter;
- completion time;
- task success;
- correction count;
- demonstration consistency.

### B. Effective DOF

Question:

> How many controllable degrees of freedom materially improve a specific task?

Metrics:
- task success;
- grasp diversity;
- planning/control complexity;
- demonstration count;
- policy convergence;
- execution robustness.

Avoid comparing nominal DOF without task context.

### C. Multimodal Intent

Compare:
- vision only;
- EMG only;
- hand pose only;
- EMG + pose;
- future: tactile/force feedback.

Metrics:
- intent-detection latency;
- false positive rate;
- task success;
- user effort;
- robustness across sessions.

---

## 10. Maturity labels

Use four explicit labels everywhere:

### `STABLE-RECIPE`
Reproduced multiple times on specified hardware.

### `EXPERIMENTAL`
Works in a constrained setup; interface may change.

### `RESEARCH`
Exploratory result or paper reproduction; no operational guarantee.

### `CONCEPT`
Architecture or hypothesis not yet executed.

Avoid ambiguous labels such as “production-ready” or “officially supported”.

---

## 11. Licensing policy

Before adding any dependency, record:

- upstream repository;
- license;
- commercial-use status;
- redistribution restrictions;
- dataset license separately from code license.

Repository code should prefer a permissive license where compatible with dependencies.

Research-only dependencies must be placed behind clearly marked documentation/configuration boundaries and never silently imported into a commercial-looking workflow.

---

## 12. Disclaimer policy

Every vendor-specific integration must say:

> This is a third-party independent personal/community research project. It is not an official repository, certified integration, or support channel of any hardware vendor. Hardware brand names and model names are used only to identify tested or documented compatibility. Product names and trademarks belong to their respective owners. Follow each vendor’s official documentation, safety requirements, and license terms.

For any vendor-specific example, the personal repository should link back to the vendor's official documentation rather than duplicating proprietary or fast-changing protocol information.

---

## 13. Split-out criteria

Do **not** create a new repository merely because a folder becomes interesting.

A module becomes an independent repository only when at least three conditions are met:

1. It has a stable public interface.
2. It is independently useful outside `physical-ai-toolbox`.
3. It has at least one reproducible working example.
4. It has its own dependency lifecycle.
5. External users would reasonably install it separately.
6. Its maintenance scope is clear.

Expected future candidates:

### `lerobot-rohand`
Split when LeRobot recording/replay is reproducibly working and the adapter can be installed independently.

### `human-hand-retargeting`
Split when at least two input sources or two robot-hand embodiments use the same internal representation.

### `human-intention-interface`
Split when EMG/other intent sources share a stable intent API and at least one robot-independent example exists.

---

## 14. v0.1 scope

Version 0.1 should contain:

- repository positioning;
- architecture;
- ecosystem map;
- hardware/software matrices;
- recipe template;
- Recipe 001 documentation;
- Recipe 002 design;
- Recipe 003 design;
- experiment template;
- licensing/disclaimer rules.

Version 0.1 should **not** attempt:

- VLA training;
- generalized humanoid control;
- official hardware drivers;
- universal robot-hand API standardization;
- polished benchmark claims without experiments.

---

## 15. Definition of success

The first release is successful if a technically competent visitor can answer within five minutes:

1. What problem is Kojima Ikuo investigating?
2. How do human signals connect to robot embodiment?
3. Which integrations have actually been tested?
4. What can I reproduce today?
5. Which upstream projects are being reused?
6. What is unofficial/personal versus vendor-official?
7. Where should I start if I have a hand, sensor, or humanoid?

The repository becomes strategically valuable when its identity is not “a collection of robotics links,” but:

> **a reproducible field notebook and integration layer for Human Intention × Physical AI.**

---

## 16. External projects to reference, not copy

Initial upstream map:

- Hugging Face LeRobot — https://github.com/huggingface/lerobot
- dex-retargeting — https://github.com/dexsuite/dex-retargeting
- LibEMG — https://github.com/LibEMG/libemg
- GMR — https://github.com/YanjieZe/GMR
- ros2_control — https://github.com/ros-controls/ros2_control
- MoveIt2 — https://github.com/moveit/moveit2
- cuRobo — https://github.com/NVlabs/curobo
- Diffusion Policy — https://github.com/real-stanford/diffusion_policy
- ACT — https://github.com/tonyzhaozh/act
- ROS Physical AI demos — https://github.com/ros-physical-ai/demos
- ROBOTIS Physical AI Tools — https://github.com/ROBOTIS-GIT/physical_ai_tools

These projects should be treated as upstream ecosystems or references. The toolbox should add integration value rather than mirror their source trees.
