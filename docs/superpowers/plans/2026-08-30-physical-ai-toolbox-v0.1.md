# Physical AI Toolbox v0.1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build the first publishable version of `physical-ai-toolbox`, a third-party, vendor-neutral personal repository that connects human intention and motion to robot hands, robot arms, humanoids, datasets, and robot-learning frameworks through reproducible adapters, recipes, experiments, and benchmarks.

**Architecture:** The repository is organized around five conceptual layers — Intention, Representation, Adaptation, Embodiment, and Learning — while keeping executable work packaged as self-contained Recipes. Upstream projects such as LeRobot, dex-retargeting, LibEMG, GMR, ROS 2, and MoveIt remain dependencies/references rather than copied frameworks. Hardware brand/model names are retained for compatibility and reproducibility, but the repository identity remains strictly third-party and independent.

**Tech Stack:** Markdown, Python 3.10+, pytest, Ruff, PyYAML, NumPy; optional integrations: LeRobot, dex-retargeting, LibEMG, ROS 2 Jazzy, GMR; GitHub Actions for documentation/link/schema checks.

**Spec:** `docs/superpowers/specs/2026-08-30-physical-ai-toolbox-design.md`

## Global Constraints

- Repository identity must use “third-party”, “independent”, “personal research”, or “community integration”; do not position it as an official extension of any company.
- Company names should not be used in top-level positioning unless legally required for attribution or licensing.
- Hardware brand and model names may be used when needed to document compatibility, reproduce an experiment, or identify an embodiment.
- Do not reimplement or redistribute vendor firmware, proprietary protocols, or official driver internals.
- Prefer thin adapters over forks.
- Keep “tested”, “partially tested”, “upstream documented”, and “concept” clearly distinct.
- Every executable Recipe must document expected output, known limitations, safety, dependencies, license, and experiment result.
- Every dependency entry must record code license separately from dataset/model license.
- Core runtime: Python >=3.10,<3.14; optional integrations may impose stricter environments (dex-retargeting currently requires Python <3.13).
- Initial ROS target where ROS is used: ROS 2 Jazzy.
- No VLA training is required for v0.1.
- No claim of universal robot-hand API standardization is allowed in v0.1.
- All physical robot examples must default to conservative velocity/action limits and require explicit hardware enablement.

---

## File Structure

```text
physical-ai-toolbox/
├── README.md
├── LICENSE
├── DISCLAIMER.md
├── CONTRIBUTING.md
├── CITATION.cff
├── pyproject.toml
├── .gitignore
├── .pre-commit-config.yaml
├── .github/
│   ├── workflows/ci.yml
│   ├── ISSUE_TEMPLATE/experiment.yml
│   ├── ISSUE_TEMPLATE/integration.yml
│   └── pull_request_template.md
├── docs/
│   ├── architecture.md
│   ├── ecosystem-map.md
│   ├── hardware-matrix.yaml
│   ├── hardware-matrix.md
│   ├── software-matrix.yaml
│   ├── software-matrix.md
│   ├── dataset-guide.md
│   ├── experiment-method.md
│   ├── benchmark-method.md
│   ├── licensing-guide.md
│   ├── glossary.md
│   └── superpowers/
│       ├── specs/2026-08-30-physical-ai-toolbox-design.md
│       └── plans/2026-08-30-physical-ai-toolbox-v0.1.md
├── src/physical_ai_toolbox/
│   ├── __init__.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── maturity.py
│   │   ├── hardware.py
│   │   ├── intent.py
│   │   └── experiment.py
│   ├── validation/
│   │   ├── __init__.py
│   │   ├── matrix.py
│   │   └── experiment.py
│   └── utils/
│       ├── __init__.py
│       └── timebase.py
├── intention/
│   ├── README.md
│   ├── emg/README.md
│   ├── eeg/README.md
│   ├── vision/README.md
│   ├── hand-pose/README.md
│   └── multimodal/README.md
├── representation/
│   ├── README.md
│   ├── human-hand/schema.yaml
│   ├── body-pose/schema.yaml
│   └── intent-schema/schema.yaml
├── adaptation/
│   ├── README.md
│   ├── lerobot/README.md
│   ├── ros2/README.md
│   ├── hand-retargeting/README.md
│   ├── whole-body-retargeting/README.md
│   └── coordinate-conventions/README.md
├── embodiments/
│   ├── README.md
│   ├── dexterous-hands/
│   │   ├── README.md
│   │   └── rohand/README.md
│   ├── robot-arms/
│   │   ├── README.md
│   │   ├── openarm/README.md
│   │   ├── aubo/README.md
│   │   └── realman/README.md
│   └── humanoids/
│       ├── README.md
│       ├── engineai-pm01/README.md
│       └── unitree-g1/README.md
├── learning/
│   ├── README.md
│   ├── lerobot-dataset/README.md
│   ├── act/README.md
│   ├── diffusion-policy/README.md
│   └── vla/README.md
├── recipes/
│   ├── README.md
│   ├── _template/
│   │   ├── README.md
│   │   ├── recipe.yaml
│   │   ├── config/example.yaml
│   │   ├── src/__init__.py
│   │   └── results/README.md
│   ├── 001-rohand-basic-control/
│   ├── 002-emg-to-hand-gesture/
│   ├── 003-human-hand-retargeting/
│   ├── 004-lerobot-data-recording/
│   ├── 005-act-pick-and-place/
│   └── 006-whole-body-plus-hand/
├── benchmarks/
│   ├── README.md
│   ├── teleoperation-quality/
│   ├── effective-dof/
│   ├── multimodal-intent/
│   └── policy-comparison/
├── experiments/
│   ├── README.md
│   └── _template/
│       ├── experiment.yaml
│       ├── README.md
│       └── results/
├── scripts/
│   ├── validate_matrices.py
│   ├── validate_experiment.py
│   └── new_experiment.py
└── tests/
    ├── test_hardware_schema.py
    ├── test_maturity.py
    ├── test_intent_schema.py
    ├── test_experiment_schema.py
    ├── test_matrix_validation.py
    └── test_recipe_metadata.py
```

---

### Task 1: Establish repository identity and governance

**Files:**
- Create: `README.md`
- Create: `DISCLAIMER.md`
- Create: `CONTRIBUTING.md`
- Create: `CITATION.cff`
- Create: `LICENSE`
- Create: `.gitignore`
- Create: `.github/pull_request_template.md`

**Interfaces:**
- Consumes: the approved v0.1 design spec.
- Produces: top-level identity and rules every later task references.

- [ ] **Step 1: Create README hero and five-layer architecture**

Use the exact top-level positioning:

```markdown
# Physical AI Toolbox

**Human Intention × Robot Embodiment × Learning**

A third-party independent personal research and integration toolbox for connecting human signals and motion to dexterous hands, robot arms, humanoids, datasets, and robot-learning frameworks.

> This repository is not an official repository, certified integration, or support channel of any hardware vendor.
```

Then include the five-layer architecture:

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

- [ ] **Step 2: Add three “Start Here” tracks to README**

Include:
- “I have a robot hand”
- “I have a human-interface sensor”
- “I have a humanoid”

Each track must point only to repository-relative paths.

- [ ] **Step 3: Create `DISCLAIMER.md`**

Required text:

```markdown
# Disclaimer

This is a third-party independent personal/community research project.

It is not an official repository, certified integration, authorized distributor resource, or support channel of any hardware vendor. Hardware brand names and model names are used only to identify tested, partially tested, upstream-documented, or concept-level compatibility.

Product names and trademarks belong to their respective owners.

Users must follow the official documentation, safety requirements, warranty conditions, and license terms of every hardware and software component used.

Physical robots can cause injury or property damage. Examples in this repository must be treated as experimental unless explicitly labeled `STABLE-RECIPE`.
```

- [ ] **Step 4: Create contribution rules**

`CONTRIBUTING.md` must require:
- upstream source links;
- code license;
- dataset/model license;
- reproducibility status;
- exact hardware brand/model;
- no “supported” wording unless maintainership is explicit;
- negative results are acceptable.

- [ ] **Step 5: Add permissive repository license**

Use MIT for original repository code, while explicitly stating that dependencies, models, datasets, vendor SDKs, and hardware assets remain under their own licenses.

- [ ] **Step 6: Commit**

```bash
git add README.md DISCLAIMER.md CONTRIBUTING.md CITATION.cff LICENSE .gitignore .github/pull_request_template.md
git commit -m "docs: establish third-party toolbox identity"
```

---

### Task 2: Add machine-readable maturity and hardware schemas

**Files:**
- Create: `src/physical_ai_toolbox/__init__.py`
- Create: `src/physical_ai_toolbox/schemas/__init__.py`
- Create: `src/physical_ai_toolbox/schemas/maturity.py`
- Create: `src/physical_ai_toolbox/schemas/hardware.py`
- Test: `tests/test_maturity.py`
- Test: `tests/test_hardware_schema.py`
- Create: `pyproject.toml`

**Interfaces:**
- Produces:
  - `MaturityLevel`
  - `EvidenceLevel`
  - `HardwareEntry`
  - `IntegrationStatus`

- [ ] **Step 1: Write failing maturity tests**

```python
from physical_ai_toolbox.schemas.maturity import MaturityLevel, EvidenceLevel

def test_maturity_values_are_fixed():
    assert [x.value for x in MaturityLevel] == [
        "stable-recipe", "experimental", "research", "concept"
    ]

def test_evidence_values_are_fixed():
    assert [x.value for x in EvidenceLevel] == [
        "tested-by-me", "partially-tested", "upstream-documented", "concept-only"
    ]
```

- [ ] **Step 2: Run tests and verify failure**

```bash
pytest tests/test_maturity.py -v
```

Expected: import failure.

- [ ] **Step 3: Implement enums**

```python
from enum import StrEnum

class MaturityLevel(StrEnum):
    STABLE_RECIPE = "stable-recipe"
    EXPERIMENTAL = "experimental"
    RESEARCH = "research"
    CONCEPT = "concept"

class EvidenceLevel(StrEnum):
    TESTED_BY_ME = "tested-by-me"
    PARTIALLY_TESTED = "partially-tested"
    UPSTREAM_DOCUMENTED = "upstream-documented"
    CONCEPT_ONLY = "concept-only"
```

- [ ] **Step 4: Write failing hardware schema test**

```python
from physical_ai_toolbox.schemas.hardware import HardwareEntry
from physical_ai_toolbox.schemas.maturity import EvidenceLevel

def test_hardware_requires_brand_and_model():
    item = HardwareEntry(
        category="dexterous-hand",
        brand="ROHand",
        model="AP002",
        evidence=EvidenceLevel.TESTED_BY_ME,
    )
    assert item.display_name == "ROHand AP002"
```

- [ ] **Step 5: Implement immutable `HardwareEntry` dataclass**

Required fields:
- `category: str`
- `brand: str`
- `model: str`
- `evidence: EvidenceLevel`
- `notes: str | None = None`
- `upstream_url: str | None = None`

Property:
- `display_name -> f"{brand} {model}"`

Reject empty `brand` and `model`.

- [ ] **Step 6: Run tests**

```bash
pytest tests/test_maturity.py tests/test_hardware_schema.py -v
```

Expected: PASS.

- [ ] **Step 7: Add project packaging**

`pyproject.toml`:
- Core Python >=3.10,<3.14; isolate optional integrations with stricter dependency bounds
- dependencies: `pyyaml>=6.0`
- dev: `pytest>=8`, `ruff>=0.6`
- Ruff line length 100
- pytest `testpaths=["tests"]`

- [ ] **Step 8: Commit**

```bash
git add pyproject.toml src tests/test_maturity.py tests/test_hardware_schema.py
git commit -m "feat: define maturity and hardware schemas"
```

---

### Task 3: Build hardware and software compatibility matrices

**Files:**
- Create: `docs/hardware-matrix.yaml`
- Create: `docs/software-matrix.yaml`
- Create: `src/physical_ai_toolbox/validation/matrix.py`
- Create: `scripts/validate_matrices.py`
- Test: `tests/test_matrix_validation.py`

**Interfaces:**
- Consumes: `HardwareEntry`, `EvidenceLevel`.
- Produces:
  - `load_hardware_matrix(path: Path) -> list[HardwareEntry]`
  - `validate_unique_hardware(entries) -> None`

- [ ] **Step 1: Seed hardware matrix**

Initial entries must include only defensible status labels:

```yaml
hardware:
  - category: dexterous-hand
    brand: ROHand
    model: A002
    evidence: tested-by-me

  - category: dexterous-hand
    brand: ROHand
    model: AP001
    evidence: tested-by-me

  - category: dexterous-hand
    brand: ROHand
    model: AP002
    evidence: tested-by-me

  - category: humanoid
    brand: ENGINEAI
    model: PM01
    evidence: tested-by-me

  - category: humanoid
    brand: Unitree
    model: G1
    evidence: upstream-documented

  - category: robot-arm
    brand: OpenArm
    model: v2.0
    evidence: partially-tested

  - category: robot-arm
    brand: AUBO
    model: collaborative-arm-series
    evidence: tested-by-me

  - category: robot-arm
    brand: Realman
    model: collaborative-arm-series
    evidence: partially-tested
```

- [ ] **Step 2: Seed software matrix**

Record:
- LeRobot — plugin/data/policy ecosystem — Apache-2.0 — production-eligible
- dex-retargeting — hand retargeting — MIT — production-eligible
- LibEMG — EMG — MIT — production-eligible
- GMR — whole-body retargeting — MIT — research integration
- ROS 2 / ros2_control — robot middleware/control — Apache-2.0 — production-eligible
- MoveIt2 — planning/manipulation — BSD-3-Clause — production-eligible
- cuRobo — accelerated motion backend — Apache-2.0 — optional/research
- DexGraspNet — dexterous grasp dataset/research — CC BY-NC 4.0 — research-only
- ACT upstream — imitation learning reference — MIT
- Diffusion Policy upstream — imitation learning reference — MIT

Each record must include:
`name`, `role`, `upstream_url`, `code_license`, `usage_class`, `notes`.

- [ ] **Step 3: Write duplicate-detection test**

```python
def test_duplicate_brand_model_rejected(tmp_path):
    ...
```

Duplicate identity is `(category, brand.casefold(), model.casefold())`.

- [ ] **Step 4: Implement matrix validator**

Reject:
- missing brand/model;
- unknown evidence;
- duplicate hardware;
- software entries without upstream URL;
- software entries without license.

- [ ] **Step 5: Add CLI**

```bash
python scripts/validate_matrices.py
```

Expected:
`hardware matrix: OK`
`software matrix: OK`

- [ ] **Step 6: Commit**

```bash
git add docs/hardware-matrix.yaml docs/software-matrix.yaml src/physical_ai_toolbox/validation scripts/validate_matrices.py tests/test_matrix_validation.py
git commit -m "feat: add hardware and software compatibility matrices"
```

---

### Task 4: Define vendor-neutral Human Hand and Intent representations

**Files:**
- Create: `src/physical_ai_toolbox/schemas/intent.py`
- Create: `representation/human-hand/schema.yaml`
- Create: `representation/intent-schema/schema.yaml`
- Create: `representation/human-hand/README.md`
- Create: `representation/intent-schema/README.md`
- Test: `tests/test_intent_schema.py`

**Interfaces:**
- Produces:
  - `HandFrame`
  - `DiscreteIntent`
  - `ContinuousIntent`

- [ ] **Step 1: Write failing tests**

Required semantics:

```python
def test_hand_frame_is_source_agnostic():
    frame = HandFrame(
        timestamp_s=1.25,
        source="camera",
        keypoints_3d=((0.0, 0.0, 0.0),),
        confidence=0.9,
    )
    assert frame.source == "camera"

def test_discrete_intent_confidence_range():
    with pytest.raises(ValueError):
        DiscreteIntent(timestamp_s=1.0, label="pinch", confidence=1.2)
```

- [ ] **Step 2: Implement data structures**

`HandFrame`:
- `timestamp_s: float`
- `source: str`
- `keypoints_3d: tuple[tuple[float,float,float], ...]`
- `confidence: float`
- optional `joint_angles_rad`
- optional `wrist_pose_xyz_quat`

`DiscreteIntent`:
- `timestamp_s`
- `label`
- `confidence`

`ContinuousIntent`:
- `timestamp_s`
- `values: tuple[float, ...]`
- `semantic_definition: tuple[str, ...]`
- `confidence`

Confidence must be within `[0,1]`.

- [ ] **Step 3: Document source adapters**

README must explain:

```text
MediaPipe ─┐
Glove ─────┼→ HandFrame → retargeting → robot embodiment
XR ────────┘
```

No representation field may contain a hardware-vendor-specific register or protocol value.

- [ ] **Step 4: Run tests and commit**

```bash
pytest tests/test_intent_schema.py -v
git add src/physical_ai_toolbox/schemas/intent.py representation tests/test_intent_schema.py
git commit -m "feat: define vendor-neutral hand and intent schemas"
```

---

### Task 5: Establish Recipe contract and metadata validation

**Files:**
- Create: `recipes/README.md`
- Create: `recipes/_template/README.md`
- Create: `recipes/_template/recipe.yaml`
- Create: `recipes/_template/config/example.yaml`
- Create: `recipes/_template/results/README.md`
- Create: `tests/test_recipe_metadata.py`

**Interfaces:**
- Produces a stable recipe metadata contract.

- [ ] **Step 1: Define recipe YAML**

```yaml
id: "000"
slug: example-recipe
title: Example Recipe
maturity: concept
goal: One measurable sentence.
hardware: []
software: []
inputs: []
outputs: []
safety_level: simulation-only
upstream:
  - name: example
    url: https://github.com/example/example
    license: MIT
metrics: []
```

- [ ] **Step 2: Define mandatory README headings**

Exact required headings:
- Goal
- Why It Matters
- Hardware
- Software
- Architecture
- Installation
- Run
- Expected Result
- Metrics
- Known Limitations
- Safety
- Licenses and Upstream
- Experiment Result
- Next Experiment

- [ ] **Step 3: Write metadata validation test**

Test that:
- recipe id is three digits;
- maturity is valid;
- goal is non-empty;
- every upstream entry contains URL and license;
- physical-hardware recipes cannot use `safety_level: none`.

- [ ] **Step 4: Add recipe index**

`recipes/README.md` table with Recipes 001–006 and current maturity.

- [ ] **Step 5: Commit**

```bash
git add recipes tests/test_recipe_metadata.py
git commit -m "feat: define reproducible recipe contract"
```

---

### Task 6: Build experiment schema and experiment generator

**Files:**
- Create: `src/physical_ai_toolbox/schemas/experiment.py`
- Create: `src/physical_ai_toolbox/validation/experiment.py`
- Create: `experiments/_template/experiment.yaml`
- Create: `experiments/_template/README.md`
- Create: `scripts/new_experiment.py`
- Create: `scripts/validate_experiment.py`
- Test: `tests/test_experiment_schema.py`

**Interfaces:**
- Produces:
  - `ExperimentMetadata`
  - `new_experiment(slug: str, date: date) -> Path`

- [ ] **Step 1: Define experiment metadata**

Required fields:
- `id`
- `date`
- `title`
- `question`
- `hypothesis`
- `hardware`
- `software_versions`
- `procedure`
- `metrics`
- `result_status`
- `limitations`
- `next_step`

- [ ] **Step 2: Write test for missing hypothesis**

Experiments without a hypothesis must fail validation unless `result_status == "exploratory"`.

- [ ] **Step 3: Implement CLI**

```bash
python scripts/new_experiment.py teleop-jitter
```

Creates:
`experiments/YYYY-MM-DD-teleop-jitter/`

- [ ] **Step 4: Add result-status enum**

Allowed:
- `planned`
- `running`
- `positive`
- `negative`
- `mixed`
- `exploratory`
- `invalid`

Preserve negative results.

- [ ] **Step 5: Commit**

```bash
git add src/physical_ai_toolbox/schemas/experiment.py src/physical_ai_toolbox/validation/experiment.py experiments scripts/new_experiment.py scripts/validate_experiment.py tests/test_experiment_schema.py
git commit -m "feat: standardize reproducible experiments"
```

---

### Task 7: Create Recipe 001 — ROHand Basic Control as the baseline embodiment recipe

**Files:**
- Create: `recipes/001-rohand-basic-control/README.md`
- Create: `recipes/001-rohand-basic-control/recipe.yaml`
- Create: `recipes/001-rohand-basic-control/config/limits.example.yaml`
- Create: `recipes/001-rohand-basic-control/src/normalize.py`
- Create: `recipes/001-rohand-basic-control/tests/test_normalize.py`
- Create: `embodiments/dexterous-hands/rohand/README.md`

**Interfaces:**
- Produces:
  - canonical normalized joint target convention;
  - no direct proprietary protocol implementation.

- [ ] **Step 1: Define normalization behavior before hardware I/O**

```python
def clamp_normalized(value: float) -> float:
    return min(1.0, max(0.0, value))
```

Write failing tests for -0.1 → 0.0, 1.2 → 1.0, 0.4 → 0.4.

- [ ] **Step 2: Implement only normalization and safety config**

Do not implement hardware transport until a public vendor interface is selected during execution.

`limits.example.yaml`:

```yaml
command_rate_hz: 20
max_normalized_step: 0.05
require_explicit_enable: true
emergency_stop_behavior: hold
```

- [ ] **Step 3: Document hardware variants**

Document as hardware identities only:
- ROHand A002
- ROHand AP001
- ROHand AP002

Do not claim feature parity between models until verified.

- [ ] **Step 4: Define success**

Recipe 001 is complete only when:
- one model completes 50 open/close cycles;
- no command exceeds configured step limit;
- communication errors are logged;
- observed joint/state data are recorded if available from the public interface.

- [ ] **Step 5: Commit**

```bash
git add recipes/001-rohand-basic-control embodiments/dexterous-hands/rohand
git commit -m "feat: add safe ROHand baseline recipe"
```

---

### Task 8: Design Recipe 002 — EMG to Hand Gesture

**Files:**
- Create: `recipes/002-emg-to-hand-gesture/README.md`
- Create: `recipes/002-emg-to-hand-gesture/recipe.yaml`
- Create: `recipes/002-emg-to-hand-gesture/config/classes.yaml`
- Create: `intention/emg/README.md`
- Create: `benchmarks/multimodal-intent/README.md`

**Interfaces:**
- Consumes: `DiscreteIntent`
- Upstream: LibEMG
- Produces: a device-independent EMG experiment contract, not a device driver.

- [ ] **Step 1: Define first classification set**

Initial classes:
- rest
- open
- close
- pinch

Do not start with >4 active gestures.

- [ ] **Step 2: Define timing parameters**

Initial experimental defaults:
- window length: 200 ms
- increment: 50 ms
- decision confidence threshold: 0.70
- consecutive-confirmation windows: 2
- rest state is mandatory

These are experiment defaults, not universal claims.

- [ ] **Step 3: Define metrics**

Mandatory:
- offline balanced accuracy;
- online false-trigger rate per minute;
- intent-to-action latency;
- session-to-session degradation;
- task completion rate.

- [ ] **Step 4: Define safety gating**

EMG output does not directly drive raw motor commands.

Pipeline must be:

```text
EMG → classifier → DiscreteIntent → action mapper → safety limiter → hand
```

- [ ] **Step 5: Document gForcePro+ as first tested sensor candidate**

Use hardware brand/model, but keep acquisition code behind a source adapter.

- [ ] **Step 6: Commit**

```bash
git add recipes/002-emg-to-hand-gesture intention/emg benchmarks/multimodal-intent
git commit -m "docs: design EMG intention recipe"
```

---

### Task 9: Design Recipe 003 — Human Hand Retargeting

**Files:**
- Create: `recipes/003-human-hand-retargeting/README.md`
- Create: `recipes/003-human-hand-retargeting/recipe.yaml`
- Create: `adaptation/hand-retargeting/README.md`
- Create: `adaptation/coordinate-conventions/README.md`
- Create: `benchmarks/teleoperation-quality/README.md`

**Interfaces:**
- Consumes: `HandFrame`
- Upstream: dex-retargeting
- Produces: vendor-neutral retargeting benchmark contract.

- [ ] **Step 1: Define coordinate contract**

Document:
- right-handed coordinate system;
- SI units: meters/radians/seconds;
- timestamp source;
- wrist frame;
- robot base frame;
- per-source transform required before retargeting.

- [ ] **Step 2: Define input-source comparison**

Minimum future sources:
- camera hand pose;
- motion glove.

Both must convert to the same `HandFrame`.

- [ ] **Step 3: Define retargeting metrics**

Mandatory:
- fingertip position error;
- joint-limit violation count;
- temporal jitter;
- end-to-end latency;
- task success;
- calibration time.

- [ ] **Step 4: Separate morphology from control**

Retargeting must output robot-joint targets only; hardware transport remains an embodiment adapter.

- [ ] **Step 5: Commit**

```bash
git add recipes/003-human-hand-retargeting adaptation/hand-retargeting adaptation/coordinate-conventions benchmarks/teleoperation-quality
git commit -m "docs: design vendor-neutral hand retargeting recipe"
```

---

### Task 10: Design Recipe 004 — LeRobot multimodal recording

**Files:**
- Create: `recipes/004-lerobot-data-recording/README.md`
- Create: `recipes/004-lerobot-data-recording/recipe.yaml`
- Create: `learning/lerobot-dataset/README.md`
- Create: `adaptation/lerobot/README.md`
- Create: `docs/dataset-guide.md`

**Interfaces:**
- Consumes: robot state/action plus optional `HandFrame`, `DiscreteIntent`, EMG, force/tactile features.
- Upstream: LeRobot plugin and dataset interfaces.
- Produces: dataset feature naming convention.

- [ ] **Step 1: Define canonical feature namespaces**

```text
observation.state
observation.images.<camera>
observation.hand_pose
observation.emg
observation.force
observation.tactile
action
task
timestamp
```

- [ ] **Step 2: Define time-alignment policy**

Every stream must have:
- native timestamp;
- monotonic host timestamp;
- sample rate;
- dropped-frame/sample count.

Do not silently interpolate raw EMG or tactile streams into camera rate.

- [ ] **Step 3: Define recording manifest**

Per session:
- hardware exact model;
- firmware/SDK version if publicly visible;
- camera specs;
- sensor placement;
- calibration identifiers;
- operator;
- task instruction;
- failure/abort reason.

- [ ] **Step 4: Define plugin split criterion**

A future standalone `lerobot-rohand` repository is created only when:
- record works;
- replay works;
- install is independent;
- at least one external machine reproduces it.

- [ ] **Step 5: Commit**

```bash
git add recipes/004-lerobot-data-recording learning/lerobot-dataset adaptation/lerobot docs/dataset-guide.md
git commit -m "docs: define multimodal LeRobot recording contract"
```

---

### Task 11: Design Recipe 005 and policy benchmark — ACT first

**Files:**
- Create: `recipes/005-act-pick-and-place/README.md`
- Create: `recipes/005-act-pick-and-place/recipe.yaml`
- Create: `learning/act/README.md`
- Create: `learning/diffusion-policy/README.md`
- Create: `learning/vla/README.md`
- Create: `benchmarks/policy-comparison/README.md`

**Interfaces:**
- Consumes: Recipe 004 dataset.
- Produces: policy-comparison protocol.

- [ ] **Step 1: Define first task**

Use a constrained pick-and-place task with:
- fixed workspace;
- 2–3 object positions;
- one target zone;
- no language requirement.

- [ ] **Step 2: Define minimum comparison**

Phase A:
- scripted or direct teleoperation baseline;
- ACT.

Phase B:
- ACT vs Diffusion Policy.

VLA remains future work.

- [ ] **Step 3: Define metrics**

Mandatory:
- success rate over >=20 trials;
- median completion time;
- human intervention count;
- demonstration count;
- training wall time;
- inference latency;
- failure taxonomy.

- [ ] **Step 4: Define failure taxonomy**

At minimum:
- perception;
- reach;
- grasp;
- slip/drop;
- trajectory;
- collision/safety abort;
- release/placement;
- timeout;
- unknown.

- [ ] **Step 5: Commit**

```bash
git add recipes/005-act-pick-and-place learning benchmarks/policy-comparison
git commit -m "docs: define ACT-first learning benchmark"
```

---

### Task 12: Design Recipe 006 — Whole body + dexterous hand

**Files:**
- Create: `recipes/006-whole-body-plus-hand/README.md`
- Create: `recipes/006-whole-body-plus-hand/recipe.yaml`
- Create: `adaptation/whole-body-retargeting/README.md`
- Create: `embodiments/humanoids/engineai-pm01/README.md`
- Create: `embodiments/humanoids/unitree-g1/README.md`

**Interfaces:**
- Upstream: GMR
- Produces: a clear separation between body retargeting and hand retargeting.

- [ ] **Step 1: Document supported upstream embodiments**

Document:
- ENGINEAI PM01
- Unitree G1
- Unitree G1 with hands if upstream remains available

Label evidence correctly: tested-by-me vs upstream-documented.

- [ ] **Step 2: Define architecture**

```text
Human
├── body pose → GMR → humanoid body target
└── HandFrame → hand retargeting → dexterous-hand target
```

Synchronization layer:
- common monotonic timestamp;
- independent safety gates;
- body and hand may be paused independently.

- [ ] **Step 3: Define initial success criterion**

Do not start with walking manipulation.

v0 experiment:
- humanoid stationary;
- upper body + arms retargeted;
- dexterous hand independently retargeted;
- 30-second synchronized sequence;
- no joint limit violation;
- latency and jitter logged.

- [ ] **Step 4: Commit**

```bash
git add recipes/006-whole-body-plus-hand adaptation/whole-body-retargeting embodiments/humanoids
git commit -m "docs: define whole-body and hand retargeting recipe"
```

---

### Task 13: Formalize the three flagship research benchmarks

**Files:**
- Create: `docs/benchmark-method.md`
- Create: `benchmarks/teleoperation-quality/protocol.yaml`
- Create: `benchmarks/effective-dof/README.md`
- Create: `benchmarks/effective-dof/protocol.yaml`
- Create: `benchmarks/multimodal-intent/protocol.yaml`

**Interfaces:**
- Produces common benchmark methodology.

- [ ] **Step 1: Teleoperation Data Quality benchmark**

Independent variable:
- teleoperation/data-acquisition method.

Metrics:
- task success;
- motion jerk;
- path length ratio;
- correction count;
- completion time;
- temporal jitter;
- demonstration-to-demonstration variance.

- [ ] **Step 2: Effective DOF benchmark**

Do not compare marketing DOF alone.

For each hand configuration:
- task;
- controllable dimension count;
- coupling constraints;
- sensory feedback;
- controller complexity;
- demonstration count;
- policy performance.

Primary hypothesis:
`More nominal DOF does not guarantee higher task utility under fixed data, control, and time budgets.`

- [ ] **Step 3: Multimodal Intent benchmark**

Conditions:
- pose only;
- EMG only;
- EMG + pose.

Primary measurements:
- earliest reliable intent detection;
- false triggers;
- action success;
- robustness across sessions.

- [ ] **Step 4: Require repeated trials**

Any comparative claim must state:
- N;
- confidence interval or dispersion;
- excluded trials and reason;
- hardware/software versions.

- [ ] **Step 5: Commit**

```bash
git add docs/benchmark-method.md benchmarks
git commit -m "docs: formalize flagship Physical AI benchmarks"
```

---

### Task 14: Add documentation maps and repository navigation

**Files:**
- Create: `docs/architecture.md`
- Create: `docs/ecosystem-map.md`
- Create: `docs/licensing-guide.md`
- Create: `docs/glossary.md`
- Create: `docs/hardware-matrix.md`
- Create: `docs/software-matrix.md`
- Modify: `README.md`

**Interfaces:**
- Consumes matrices and Recipe indexes.
- Produces human-readable navigation.

- [ ] **Step 1: Architecture page**

Explain why the five conceptual layers coexist with recipe-oriented execution.

- [ ] **Step 2: Ecosystem map**

Reference, do not copy:
- LeRobot;
- ROS Physical AI demos;
- ROBOTIS Physical AI Tools;
- dex-retargeting;
- LibEMG;
- GMR;
- ros2_control;
- MoveIt2;
- cuRobo.

For each, state:
- what it solves;
- what this toolbox adds;
- what this toolbox intentionally does not duplicate.

- [ ] **Step 3: Licensing guide**

Explicitly separate:
- source code license;
- model weights license;
- dataset license;
- vendor SDK terms;
- trademarks.

- [ ] **Step 4: Add “What works today?” README table**

Columns:
- Recipe
- Hardware
- Status
- Evidence
- Last Verified
- Result

- [ ] **Step 5: Commit**

```bash
git add README.md docs
git commit -m "docs: add architecture, ecosystem, and licensing maps"
```

---

### Task 15: CI and quality gates

**Files:**
- Create: `.github/workflows/ci.yml`
- Create: `.pre-commit-config.yaml`
- Create: `.github/ISSUE_TEMPLATE/experiment.yml`
- Create: `.github/ISSUE_TEMPLATE/integration.yml`

**Interfaces:**
- Enforces repository contracts.

- [ ] **Step 1: CI workflow**

On push and PR:
- Python 3.10 and 3.12;
- `pip install -e .[dev]`;
- `ruff check .`;
- `pytest -q`;
- `python scripts/validate_matrices.py`.

- [ ] **Step 2: Add recipe metadata CI scan**

Test discovers every `recipes/[0-9][0-9][0-9]-*/recipe.yaml` and validates it.

- [ ] **Step 3: Add experiment Issue template**

Required form fields:
- question;
- hardware brand/model;
- upstream dependencies;
- metric;
- safety note.

- [ ] **Step 4: Add integration Issue template**

Required fields:
- source device/framework;
- target device/framework;
- public API/documentation link;
- license;
- exact hardware model;
- desired evidence level.

- [ ] **Step 5: Commit**

```bash
git add .github .pre-commit-config.yaml
git commit -m "ci: enforce toolbox reproducibility contracts"
```

---

### Task 16: v0.1 release gate

**Files:**
- Modify: `README.md`
- Create: `CHANGELOG.md`
- Create: `docs/release-checklist.md`

**Interfaces:**
- Produces first publishable release.

- [ ] **Step 1: Run full verification**

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest -q
python scripts/validate_matrices.py
```

Expected: all pass.

- [ ] **Step 2: Verify no accidental official positioning**

Run:

```bash
grep -RniE "official (adapter|driver|support|integration)|certified" . \
  --exclude-dir=.git
```

Review every match; only disclaimer/negative statements are allowed.

- [ ] **Step 3: Verify all hardware mentions include model where technically relevant**

Manually review hardware-matrix and Recipes 001–006.

- [ ] **Step 4: Tag v0.1**

`CHANGELOG.md` should state:
- architecture established;
- machine-readable matrices;
- Recipe/Experiment contracts;
- six initial Recipes specified;
- three benchmark programs defined;
- no official vendor support implied.

- [ ] **Step 5: Commit and tag**

```bash
git add README.md CHANGELOG.md docs/release-checklist.md
git commit -m "release: prepare physical-ai-toolbox v0.1"
git tag -a v0.1.0 -m "Physical AI Toolbox v0.1"
```

---

## Execution Order

The first executable milestone is not “all 16 tasks.” It is:

**Milestone A — Publishable knowledge/research scaffold**
Tasks 1–6, 8–16 documentation portions.

**Milestone B — First real hardware baseline**
Task 7 on ROHand A002/AP001/AP002 using only a selected public interface.

**Milestone C — Human intention**
Recipe 002 with gForcePro+ + LibEMG.

**Milestone D — Human hand retargeting**
Recipe 003 with camera or motion glove → `HandFrame` → dex-retargeting → ROHand.

**Milestone E — Robot learning**
Recipe 004 → Recipe 005.

**Milestone F — Humanoid integration**
Recipe 006 on ENGINEAI PM01 and later Unitree G1 when hardware access permits.

---

## v0.1 Non-Goals

Do not add these before the above gates are met:

- custom VLA model;
- custom foundational robotics model;
- universal robot SDK abstraction;
- replacement ROS distribution;
- firmware or low-level motor-control implementation;
- unsupported claims comparing commercial hardware;
- giant “awesome list” of papers and links;
- standalone repos before split criteria are satisfied.

---

## Self-Review Summary

- Spec coverage: identity, five-layer model, recipes, experiment discipline, benchmark program, licensing, disclaimer, split criteria, v0.1 scope, and success definition are all mapped to tasks.
- Interface consistency: maturity/evidence enums feed hardware matrix, Recipe metadata, and experiment rules; `HandFrame` and intent types feed Recipes 002–004.
- Scope control: implementation deliberately stops before proprietary hardware transport or VLA training.
- Primary differentiation preserved: Human Intention, Hand Retargeting, data quality, Effective DOF, multimodal experiments, and cross-embodiment integration.
