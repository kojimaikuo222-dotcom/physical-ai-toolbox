# Adapter Strategy

## Principle: adapters are replaceable; experiments are durable

A hardware adapter is a means to an experiment, not the identity of the repository. The durable assets should be:

- semantic input/output schemas;
- calibration records;
- synchronized data;
- benchmark protocols;
- failure taxonomy;
- reproducible evidence.

## LeRobot third-party plugin path

LeRobot discovers third-party robot, teleoperator, and camera plugins by package prefix. A future independently installable ROHand plugin should therefore use a drop-in package such as:

```text
lerobot_robot_rohand
```

The package should remain explicitly third-party.

### Proposed layers

```text
LeRobot Robot API
       ↓
ROHand LeRobot adapter
       ↓
capability mapper + safety limiter
       ↓
backend protocol
   ┌────┼──────────┐
   ↓    ↓          ↓
public  ROS 2      mock/replay
SDK     bridge     backend
```

The adapter should not contain copied firmware/protocol logic.

## Capability-based models

Do not hard-code “all models have the same features.” Describe observed capabilities per exact model:

```yaml
model: ROHand AP002
capabilities:
  position_command: unknown-until-verified
  joint_state: unknown-until-verified
  force: unknown-until-verified
  tactile: unknown-until-verified
```

`unknown-until-verified` is preferable to an inferred feature claim.

## Canonical action boundary

For the first adapter milestone, keep the public action surface intentionally small:

```text
normalized joint/actuator targets
+ explicit enable state
+ action timestamp
```

Only add force/torque/grasp abstractions after a reproducible task requires them.

## Canonical observation boundary

Expose only semantically verified data. Candidate namespaces:

```text
observation.state.position
observation.state.velocity      # only if genuinely available/derived with definition
observation.force              # capability-gated
observation.tactile            # capability-gated
observation.health             # only public, defined fields
```

## Backends

### Public SDK backend
Preferred when a stable public Python API exists. The adapter translates SDK-level state/actions into LeRobot semantics.

### ROS 2 backend
Useful when a robot/hand already has a reliable ROS 2 interface and a generic LeRobot↔ROS bridge avoids duplicate hardware code.

### Mock/replay backend
Required for CI. It should:

- emulate connection state;
- accept bounded actions;
- produce deterministic state;
- replay recorded failure cases;
- never pretend to validate real hardware timing.

## Split-out gate for `lerobot_robot_rohand`

Do not create a standalone repository until all are true:

1. one exact ROHand model records an episode through unmodified upstream LeRobot;
2. the same episode can be replayed/inspected;
3. hardware disable/limit behavior is tested;
4. mock CI covers connection/action/state contracts;
5. package installs independently;
6. a second machine reproduces the setup from README alone.
