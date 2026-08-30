# ROHand A002 / AP001 / AP002

Third-party integration notes for these exact dexterous-hand models.

## Boundary

This toolbox does not replace firmware, protocol documentation, or an official SDK. Hardware transport must use a publicly available interface and remain isolated behind the embodiment layer.

## First questions to verify per model

- joint naming/order;
- command units/ranges;
- state feedback fields and rates;
- force/tactile availability;
- communication recovery behavior;
- safe action-rate and step limits.

Do not assume A002, AP001, and AP002 expose identical state/action features merely because they share a product family.
