# ROHand A002 / AP001 / AP002

Third-party integration notes for these exact dexterous-hand models.

## Boundary

This toolbox does not replace firmware, protocol documentation, or the public OHand Serial SDK. Hardware transport remains isolated behind the embodiment layer. USB-RS485 describes the electrical/transport path and does not imply Modbus.

## v0.1 verification scope

AP001 is the sole physical-verification target because it is the available first-test hand. A002 and AP002 have architecture-level profiles only and remain hardware-pending.

## Profiles

All three profiles use the semantic order `thumb, index, middle, ring, little, thumb_rotation` and six logical position actuators. Protocol generation and capabilities are checked at runtime; profile presence is not hardware evidence.

## First questions to verify per model

- joint naming/order;
- command units/ranges;
- state feedback fields and rates;
- force/tactile availability;
- communication recovery behavior;
- safe action-rate and step limits.

Do not assume A002, AP001, and AP002 expose identical state/action features merely because they share a product family.
