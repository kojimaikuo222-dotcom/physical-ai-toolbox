# Human Hand Representation

All hand-input devices should convert to the same semantic frame before robot retargeting.

```text
Camera ─┐
Glove ──┼→ HandFrame → retargeting → embodiment adapter
XR ─────┘
```

No field should contain a vendor-specific register or motor command.
