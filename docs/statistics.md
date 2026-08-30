# Statistics for Small Robotics Experiments

This repository is not a leaderboard. The goal is to prevent strong claims from weak trial counts.

## Report raw counts first

For success/failure tasks, always report:

```text
successes / total trials
```

before a percentage.

## Binomial success uncertainty

For task success, prefer a Wilson confidence interval rather than only `p = successes / N`, especially when N is small or success is near 0%/100%.

## Continuous metrics

For completion time, latency, jitter, and path metrics report:

- N;
- median;
- interquartile range;
- mean and standard deviation when distribution shape makes them meaningful;
- min/max only as descriptive context, not stability evidence.

## Paired comparisons

When the same object pose/operator/task seed is used under two conditions, preserve the pairing. Paired designs reduce nuisance variance and are especially useful for teleoperation and retargeting comparisons.

## Operator learning effect

Teleoperation performance can improve simply because the operator becomes familiar with the interface. Counterbalance condition order or separate training runs from measured runs.

## Session leakage

EMG and human-hand data collected continuously within one session are strongly correlated. Random window splitting can create misleadingly optimistic results. Split by session for normal evaluation and by person when testing subject generalization.

## Minimum evidence language

- `<10` trials/condition: demo/pilot evidence only.
- `10–19`: exploratory comparison.
- `>=20`: minimum default for toolbox quantitative comparisons, not a universal statistical guarantee.
- larger N should be chosen based on variance and decision importance.
