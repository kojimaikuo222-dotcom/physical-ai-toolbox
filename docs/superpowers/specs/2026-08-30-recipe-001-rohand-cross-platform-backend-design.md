# Recipe 001 ROHand Cross-Platform Backend Design

**Date:** 2026-08-30

**Status:** Revised after review; awaiting approval of this written specification

**Scope:** Recipe 001 — ROHand Basic Control

**Project position:** Third-party independent integration; not an official OYMotion project

## Objective

Turn Recipe 001 from a normalization-only protocol into the first hardware-backed experiment while preserving the existing normalized safety boundary and keeping all vendor communication behind a thin adapter. ROHand AP001 is the sole v0.1 physical-verification target because it is the hardware available for the first real test.

The implementation must support the software path on macOS, Linux, and Windows. The first transport is serial, with USB-RS485 as the preferred host connection candidate. USB-RS485 describes the electrical/host transport layer only; it does not imply Modbus. The selected backend communicates through the public OHand Serial SDK. CAN and ROS 2 remain optional future backends. No transport behavior, register map, packet framing, checksum, or other proprietary protocol logic will be copied into this repository.

## Non-goals

- Reimplementing OYMotion SerialCtrl, Modbus-RTU register mapping, CAN framing, firmware behavior, or calibration logic.
- Claiming that OYMotion officially supports macOS when its published Python SDK documentation lists Windows and Linux.
- Assuming that A002, AP001, and AP002 have identical firmware, protocol generation, force sensing, tactile sensing, limits, or recovery behavior.
- Claiming a hardware-verified result for A002 or AP002 in v0.1; both remain profile-defined and hardware-pending.
- Adding LeRobot, ROS 2, retargeting, EMG, force control, tactile control, automatic calibration, or policy control to Recipe 001.
- Automatically selecting a serial device under any discovery result, including when only one candidate is present.
- Opening a serial port or sending any device request during ordinary test execution, import, object construction, configuration validation, or port enumeration.

## Public upstream dependency

The initial backend will use the public OYMotion Python SDK:

- Repository: `https://github.com/oymotion/ohand_serial_sdk_python`
- Inspected revision: `2e95b77dbe7a9d1a2ef8d9f3d0838025f0384e02`
- Package metadata name: `ohand_serial_sdkpy`
- Upstream-declared license: BSD-3-Clause in `setup.py`
- Upstream dependencies at the inspected revision: `pyserial==3.5` and `python-can==4.5.0`

The inspected revision has no top-level license file. Project documentation will therefore describe the license exactly as “BSD-3-Clause declared in upstream package metadata.” The toolbox will depend on the SDK rather than copy SDK source.

The dependency will be optional. Installing the base toolbox must not install robot hardware dependencies. The initial reproducible installation method will pin the Git revision above until the upstream publishes an appropriate immutable release tag or package version that has been inspected.

Public references used for this design:

- OYMotion Python SDK guide: `https://oymotion.github.io/ROHand/SDK/ROH_SDK_Python/`
- ROHand A001/A002 product resources: `https://oymotion.github.io/ROHand/ROH-A001&A002/`
- ROHand AP001 product resources: `https://oymotion.github.io/ROHand/ROH-AP001/`
- ROHand AP002 product resources: `https://oymotion.github.io/ROHand/ROH-AP002/`
- OYMotion ROS 2 package: `https://github.com/oymotion/rohand_ros2_pkg`
- pySerial port discovery documentation: `https://pyserial.readthedocs.io/en/latest/tools.html`

## Platform support policy

Platform support is recorded at three separate evidence levels.

| Evidence level | Meaning |
|---|---|
| `upstream-supported` | The operating system is explicitly named by OYMotion for the selected SDK. |
| `toolbox-software-tested` | Imports, configuration, discovery, safety, conversion, logging, and fake-backend behavior pass in CI on the platform. |
| `hardware-verified` | An exact OS, architecture, adapter, ROHand model, firmware, and transport combination completed the applicable physical test. |

Initial targets:

| Platform | Serial software target | Initial evidence |
|---|---|---|
| macOS Intel | Supported by the toolbox | `toolbox-software-tested` after CI; hardware pending |
| macOS Apple Silicon | Supported by the toolbox | `toolbox-software-tested` after CI; hardware pending |
| Ubuntu Linux x86_64/arm64 | Supported by the toolbox | upstream-supported; hardware pending per setup |
| Windows x64 | Supported by the toolbox | upstream-supported; hardware pending per setup |

The first known development machine is macOS 12.7.4 on Intel x86_64 with Python 3.13.12. This satisfies the upstream SDK's documented Python 3.12-or-newer requirement, but it does not by itself prove USB adapter or hardware compatibility.

CI will test Python 3.12 and 3.13 on macOS, Ubuntu, and Windows. Hardware tests will never run in ordinary CI.

## Transport policy

### Serial backend: first implementation

The first backend uses the public OHand Serial SDK with an explicit serial port. It is intended for a direct UART connection exposed as a host serial device or for a USB-RS485 converter, depending on the exact hand and adapter configuration. USB-RS485 identifies the electrical and transport path between the host and hand; it does not select or imply Modbus-RTU. Protocol framing and device operations remain entirely inside the public SDK.

The toolbox will not guess the electrical interface from a device path. The user must confirm the actual wiring, power, grounding, device communication mode, and adapter type from the relevant public hardware documentation.

Serial configuration contains:

```yaml
transport: serial
port: /explicit/operating-system/device/path
baudrate: 115200
model: AP001  # v0.1 physical-verification target; profiles also exist for A002 and AP002
hand_id: 2    # explicit value confirmed by the user
master_id: 1
```

`port`, `model`, and `hand_id` are required. The baud rate and master ID may have documented defaults, but the effective values are always printed and logged before a connection is attempted.

### CAN backend: deferred

CAN remains represented by the backend boundary but is not implemented or advertised as working in the first milestone. CAN depends on the selected USB-CAN device, operating-system driver, and `python-can` interface plugin. Linux SocketCAN, Windows PCAN, and macOS-compatible CAN drivers must be validated independently.

### ROS 2 backend: deferred

The public ROHand ROS 2 package remains a reference and possible Linux-oriented backend. It is not a dependency of Recipe 001. The current public AP001 ROS 2 startup flow may reset force sensing after identifying compatible hardware, so it cannot serve as the strictly read-only first probe.

### Raw Modbus/register backend: excluded

Recipe 001 will not contain copied ROHand register constants or direct vendor register operations. Public examples may be used as documentation evidence, but the toolbox will not recreate their protocol implementation.

## Model profiles

The backend uses explicit profiles for the three named hardware identities.

```text
A002  -> six position actuators; Gen1 expectation verified at runtime
AP001 -> six position actuators; Gen2 expectation verified at runtime
AP002 -> six position actuators; Gen2 expectation verified at runtime
```

The initial semantic actuator order is:

```text
thumb, index, middle, ring, little, thumb_rotation
```

The v0.1 physical-verification scope is deliberately narrower than the profile scope:

| Model | v0.1 role | Evidence status before a physical run |
|---|---|---|
| A002 | Architecture-level profile only | `hardware-pending` |
| AP001 | Sole physical-verification target | `hardware-pending` until the approved AP001 procedure passes |
| AP002 | Architecture-level profile only | `hardware-pending` |

After a successful physical procedure, only the exact tested AP001 setup may be marked `hardware-verified`. A002 and AP002 remain profile-defined and `hardware-pending`; profile presence is not evidence of physical compatibility.

Each profile records its expected protocol generation, actuator count, semantic names, and verified capabilities. A profile mismatch prevents hardware enablement. A returned protocol or hardware version is logged as evidence; it is not treated as reliable automatic model identification unless the public interface provides an unambiguous documented mapping.

Only normalized logical position is enabled in this milestone. Force, tactile, current, velocity, and health fields remain unavailable unless a later model-specific experiment defines and verifies their semantics.

## Architecture

```text
normalized logical requested target
          |
          v
existing normalized logical clamp
          |
          v
explicit-enable + state-known + step + rate safety gate
          |
          v
ROHandBackend semantic boundary
          |
          v
OHandSdkBackend conversion and error mapping
          |
          v
public OYMotion Python SDK
          |
          v
explicit serial device
```

The existing recipe normalization function remains the source of the closed `[0.0, 1.0]` normalized logical position convention. It will be extended with vector validation and step limiting rather than replaced with vendor units.

The hardware backend accepts only normalized logical targets that have already passed the safety gate. It still validates dimensions and bounds defensively. The backend converts normalized logical positions to the SDK's public logical position range immediately before calling the SDK and converts state back to normalized logical positions immediately after reading it.

## Components and files

### New files

`src/physical_ai_toolbox/embodiments/__init__.py`

- Marks the executable embodiment-adapter package.

`src/physical_ai_toolbox/embodiments/rohand.py`

- Defines immutable connection configuration and state records.
- Defines the minimal `ROHandBackend` protocol.
- Enumerates serial candidates without opening them.
- Implements the optional OYMotion SDK backend through dependency injection and delayed imports.
- Converts logical positions and maps SDK return codes into typed toolbox errors.
- Contains no packet, checksum, register, or firmware implementation.

`recipes/001-rohand-basic-control/src/run.py`

- Orchestrates discovery, dry-run, read, and movement modes.
- Defaults to dry-run behavior.
- Requires explicit configuration and separate enable confirmation for writes.
- Writes structured state and event logs.

`tests/test_rohand_backend.py`

- Tests the adapter against a fake public-SDK facade.

`tests/test_recipe_001_safety.py`

- Tests the normalized safety and orchestration gates without hardware.

### Existing files to change

`recipes/001-rohand-basic-control/src/normalize.py`

- Preserve `clamp_normalized`.
- Add finite-number validation, six-element target validation, and per-step limiting.

`recipes/001-rohand-basic-control/config/limits.example.yaml`

- Preserve the 20 Hz cap, 0.05 maximum normalized step, explicit enable requirement, and hold stop behavior.
- Add serial connection fields as explicit examples rather than detected facts.
- Add a more conservative first deliberate movement step of 0.01.

`recipes/001-rohand-basic-control/README.md`

- Document installation, platform evidence, discovery, dry-run, read-only probe, physical gates, and exact upstream revision.

`recipes/001-rohand-basic-control/recipe.yaml`

- Record the public SDK and declared license.
- Record the serial backend without claiming a verified physical result.

`embodiments/dexterous-hands/rohand/README.md`

- Document model profiles, transport choices, platform evidence, and unresolved capabilities.

`docs/software-matrix.yaml`

- Add the public SDK with its pinned source, role, upstream-declared license, and optional usage class.

`pyproject.toml`

- Add an optional `rohand` dependency group pinned to the inspected SDK revision.
- Include Recipe 001 tests in the standard test discovery configuration.

## Backend contract

The semantic contract is intentionally small:

```python
class ROHandBackend(Protocol):
    def connect(self) -> DeviceIdentity: ...
    def read_state(self) -> ROHandState: ...
    def write_positions(self, normalized_logical_targets: tuple[float, ...]) -> None: ...
    def close(self) -> None: ...
```

Serial enumeration is a separate pure operation:

```python
def list_serial_candidates() -> tuple[SerialCandidate, ...]: ...
```

Importing the package, creating a configuration, creating a backend, and listing serial candidates cannot call `connect`, open a port, or send data.

## Device discovery and identification

Discovery and identification are deliberately separate.

### Discovery

`serial.tools.list_ports.comports()` returns candidate devices and available metadata:

- device path or COM name;
- description;
- hardware identifier;
- USB VID/PID when available;
- serial number when available;
- USB location when available.

Candidates may be ranked using descriptive metadata such as CH340 or USB serial, but metadata is not sufficient to identify a ROHand. On macOS, `/dev/cu.*` candidates are presented before corresponding `/dev/tty.*` candidates because callout devices are the preferred user-initiated serial endpoint. This is presentation order only: discovery never auto-selects a port, even when exactly one candidate is present. Every platform requires the user to supply or explicitly confirm the device path or COM name.

Discovery does not open a candidate or test whether it responds.

### Read-only identification probe

After separate physical-device approval, the backend opens only the explicit port and sends these public SDK read requests:

```text
HAND_GetProtocolVersion
HAND_GetHardwareVersion
HAND_GetFirmwareVersion
```

The probe does not scan hand IDs and does not send reset, calibration, force reset, position, speed, or custom write commands. A timeout or mismatch closes the port, records the failure, and leaves hardware enablement false.

## State read

The initial state operation uses the public SDK logical-position call:

```python
HAND_GetFingerPosAll(
    hand_id,
    target_pos=[0] * 6,
    current_pos=[0] * 6,
    motor_cnt=[6],
    remote_err=[],
)
```

The backend records both the reported device target position (`target_pos`) and reported current position (`current_pos`). Each logical value is validated within `0..65535` and converted using:

```text
normalized_logical_position = logical_position / 65535.0
```

State fields and logs use the explicit name `normalized_logical_position` so that the value is not confused with a calibrated joint angle, Cartesian position, or physical displacement.

Invalid dimensions, invalid ranges, SDK errors, remote errors, or timeouts produce no state update and keep writes disabled.

## Safety state machine

```text
DISCONNECTED
    -> CONNECTED_UNVERIFIED
    -> IDENTITY_VERIFIED
    -> STATE_KNOWN
    -> ENABLED
    -> STATE_KNOWN or DISCONNECTED
```

Rules:

- Only an explicit user action can transition `STATE_KNOWN` to `ENABLED`.
- Disconnect, timeout, protocol mismatch, invalid state, SDK error, rate violation, or stop request clears `ENABLED`.
- A requested normalized logical target is clamped to `[0.0, 1.0]` and limited relative to the last observed or accepted target.
- The normal maximum step is 0.05 per actuator.
- The first deliberate physical movement uses 0.01 on one actuator.
- The initial sustained command rate is capped at 20 Hz; the first movement procedure operates at no more than 1 Hz.
- No force, current-limit, PID, calibration, node-ID, firmware, or self-test setting is changed.
- An independent physical stop remains required; software disable is not represented as an emergency stop.

## First physical command sequence

The implementation and software tests stop before this sequence. Each physical stage requires explicit approval.

1. Enumerate ports without opening them.
2. Open the explicit port and run the read-only identity probe.
3. Read current and target logical position for all six actuators.
4. Confirm the reported actuator order and direction against the exact model documentation and unloaded hand.
5. Perform the first write by replaying the reported `target_pos` vector through `HAND_SetFingerPosAll`, using the lowest AP001-verified nonzero speed. Replaying the device's target, rather than `current_pos`, leaves the requested endpoint unchanged if the mechanism is still settling and is the no-intentional-displacement write-path check.
6. Read state again and require no unexpected displacement or error.
7. Move only the confirmed index actuator by 0.01 normalized in a direction that remains in range, at no more than 1 Hz.
8. Read state, record the observed change, and return to the recorded starting target.
9. Disable writes and close the port.

No fixed numeric SDK speed is specified until the exact model's public documentation or observed configuration establishes a valid conservative value. This avoids treating “valid unsigned byte” as a verified safe physical speed.

## Observability

Each device operation records:

```text
host monotonic timestamp
operation identifier
configured model
transport and explicit port
hand ID and master ID
reported protocol, firmware, and hardware versions
requested normalized logical target
limited normalized logical target
SDK logical target
observed logical and normalized logical state
clamp or step-limit event
SDK and remote error
safety state before and after the operation
```

Logs do not claim physical latency from a host round trip alone. Command/state latency is recorded only when its start and end definitions are explicit.

## Error handling

- Missing optional SDK: explain how to install the `rohand` extra; base package remains usable.
- Missing port: list candidates without opening them and require an explicit selection.
- Multiple candidates: refuse automatic selection.
- Permission or driver failure: report the platform error without retrying writes.
- Timeout: close or disable according to context and record the SDK error.
- Protocol/model mismatch: close the connection and refuse enablement.
- Invalid state payload: discard it and refuse enablement.
- Write failure: clear enablement immediately; do not retry automatically.
- Disconnect: clear enablement and require a new identity and state read before any later write.

## TDD sequence

Implementation follows red-green-refactor in this order:

1. Serial discovery returns structured candidates and never opens a port.
2. Discovery always requires an explicitly supplied or confirmed port, including when only one candidate is present.
3. Backend construction and import have no device side effects.
4. Logical positions convert correctly to and from `normalized_logical_position` values.
5. Model/protocol mismatch prevents the verified state.
6. A successful fake read creates a timestamped `ROHandState`.
7. Writes fail while disconnected, unverified, state-unknown, or disabled.
8. Step and rate violations are limited or rejected according to configuration.
9. SDK errors clear enablement and appear in event records.
10. Dry-run orchestration completes without calling the SDK transport.
11. A fake-backend no-displacement write replays reported `target_pos`, not `current_pos`.
12. A fake-backend hold write and 0.01 single-actuator cycle satisfy the full software flow.

External behavior is asserted through state, returned records, exceptions, and logs. A fake SDK facade is used only at the unavoidable hardware boundary.

## Verification

Before implementation is called complete:

- Run the focused tests and confirm each new test was observed failing before its implementation.
- Run the complete repository test suite.
- Run Ruff over the complete repository.
- Run hardware and software matrix validation.
- Run `git diff --check`.
- Run the software-only matrix on macOS, Ubuntu, and Windows for Python 3.12 and 3.13.
- Confirm that no ordinary test, import, discovery command, or dry-run opens a serial/CAN device.
- Confirm that AP001 remains `hardware-pending` until its physical procedure is explicitly approved and executed successfully.
- Confirm that A002 and AP002 remain profile-defined and `hardware-pending` throughout v0.1.

## Acceptance criteria for the implementation milestone

- The base package works without ROHand dependencies.
- The optional serial backend imports and passes software tests on macOS, Linux, and Windows.
- A deterministic fake backend covers the complete Recipe 001 flow.
- Port discovery is read-only, presents macOS `/dev/cu.*` candidates preferentially, and never auto-selects a port.
- The normalized `[0.0, 1.0]`, 0.05 step, 20 Hz rate, explicit-enable, and hold-stop constraints remain enforced outside the vendor SDK.
- A002, AP001, and AP002 remain separate profiles with no inferred force/tactile parity.
- AP001 is the only v0.1 physical-verification target; A002 and AP002 remain profile-defined and hardware-pending.
- All hardware communication is delegated to the pinned public SDK.
- USB-RS485 is described only as an electrical/transport layer and is not treated as evidence of Modbus; the backend uses the public OHand Serial SDK.
- Documentation names the exact upstream revision and its upstream-declared license.
- The implementation stops before opening or commanding physical hardware unless the user separately approves that stage.
