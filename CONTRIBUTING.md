# Contributing

Contributions are welcome when they improve reproducibility, integration clarity, or experimental evidence.

## Every integration contribution must include

- exact hardware **brand + model**;
- public upstream documentation or repository URL;
- code license;
- dataset/model license when applicable;
- evidence level (`tested-by-me`, `partially-tested`, `upstream-documented`, or `concept-only`);
- safety considerations;
- a reproducible expected result;
- limitations and failed cases.

## Language rules

Do not describe a third-party integration as “official”, “certified”, or “supported” unless an authoritative source explicitly establishes that status. Prefer “tested”, “documented upstream”, “experimental”, or “community integration”.

## Negative results

Negative and mixed results are valuable. Do not delete a failed experiment merely because the result was disappointing; classify it and explain why it failed.

## Fork policy

Prefer an upstream dependency or thin adapter. Fork only when an upstream interface cannot support the experiment and the divergence is documented.
