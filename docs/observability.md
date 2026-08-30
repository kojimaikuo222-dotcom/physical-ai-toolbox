# Observability

Physical AI debugging requires evidence at every boundary.

## Minimum event record

Every adapter should be able to log:

```text
host_monotonic_timestamp
source_timestamp (if available)
command_id / frame_id
input summary
output summary
limit/clamp event
communication error
safety state
```

## Latency decomposition

Avoid reporting one opaque “latency” number when possible. Separate:

```text
sensor acquisition
→ preprocessing/inference
→ retargeting/planning
→ transport
→ robot response observation
```

This distinction matters when comparing EMG, camera hand pose, glove, XR, or learned policies.

## Failure records

A failure should preserve enough context to replay the software portion later. Prefer synchronized logs + video over video alone.
