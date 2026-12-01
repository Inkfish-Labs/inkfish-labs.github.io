---
title: Introduction
description: Follow one pendulum experiment from measurements to a finished figure with OctoPy.
nav_order: 0
---

# From experiment to result

This introduction follows one small experiment from raw readings to a saved
figure. By the end, you will have learned how to:

- attach uncertainties to measured values;
- propagate uncertainty through a calculation;
- fit a physical relationship;
- calculate a result from a fitted parameter; and
- create and save a clear scientific plot.

> **The experiment:** Estimate gravitational acceleration by measuring a
> pendulum's period at several lengths. For small oscillations,
> $$T^2 = (4\pi^2/g)L$$, so the slope of a fit of $$T^2$$ against $$L$$
> can be used to calculate $$g$$.

## 1. Install OctoPy

Install the published package in your Python environment:

```shell
python -m pip install inkfish-octopy
```

The example also uses NumPy, which is installed with OctoPy.

## 2. Record measurements and uncertainty

Represent each set of readings as a `Measurement`. Each value can carry its
own uncertainty, but this example uses a constant uncertainty for every period
reading. Length uncertainty is omitted, which is a limitation to keep in mind.

```python
from octopy import Measurement

length = Measurement.from_estimate(
    [0.25, 0.40, 0.55, 0.70, 0.85, 1.00],
    unit="m",
)
period = Measurement.from_estimate(
    [1.01, 1.27, 1.48, 1.68, 1.85, 2.01],
    0.02,
    unit="s",
)
```

**What this teaches:** instruments return estimates, so uncertainty should
travel with the data instead of being kept in a separate spreadsheet column.

## 3. Transform the data

Square the measured period. OctoPy carries the uncertainty through the
calculation automatically.

```python
period_squared = period**2
print("Squared periods:", period_squared.value)
print("Propagated uncertainties:", period_squared.uncertainty)
```

**What this teaches:** derived quantities retain their uncertainty. You do not
need to manually reapply an error-propagation formula for this arithmetic.

## 4. Fit the relationship

Fit period squared against pendulum length. A linear polynomial is appropriate
because the small-angle pendulum equation predicts a straight line through the
origin, apart from experimental offsets.

```python
from octopy import polynomial_fit

fit = polynomial_fit(length, period_squared)
```

The returned fit includes the slope, intercept, covariance information, and
fit statistics. Inspecting the reduced chi-squared helps show whether the
scatter is consistent with the supplied uncertainties.

```python
print(f"Slope: {fit.coefficients[0]:.3f} s²/m")
print(f"Reduced chi-squared: {fit.reduced_chi_squared:.2f}")
```

**What this teaches:** fitting produces evidence and diagnostics, not just a
line to draw through the points.

## 5. Calculate the result

The slope of \(T^2\) against \(L\) is \(4\pi^2/g\), so rearrange the equation:

```python
import numpy as np

gravity = 4 * np.pi**2 / fit.coefficients[0]
print(f"Estimated g: {gravity:.2f} m/s²")
```

For these illustrative readings, the result is about **9.83 m/s²**.

**What this teaches:** keep the result connected to the fitted model and its
units, then state the assumptions that qualify it.

## 6. Plot, style, and save

Use `scatter_with_fit` for the data and fitted line. `apply_theme` sets a
global visual preset, and `finish_plot` handles layout and saving.

```python
from octopy import apply_theme, finish_plot, scatter_with_fit

apply_theme(preset="paper")
fig = scatter_with_fit(
    length,
    period_squared,
    title="Pendulum period versus length",
    xlabel="Length (m)",
    ylabel="Period squared (s²)",
    label="Measurements",
)
finish_plot(fig, filename="pendulum_gravity.png", dpi=180)
```

**What this teaches:** analysis and presentation are separate choices. The
plotting helper builds the scientific content; the style preset makes the
figure suitable for its destination.

## Complete program

Combine those steps in one script, or
[download the equivalent pendulum example]({{ '/examples/pendulum_gravity.py' | relative_url }}).

```python
import numpy as np

from octopy import (
    Measurement,
    apply_theme,
    finish_plot,
    polynomial_fit,
    scatter_with_fit,
)

length = Measurement.from_estimate(
    [0.25, 0.40, 0.55, 0.70, 0.85, 1.00], unit="m"
)
period = Measurement.from_estimate(
    [1.01, 1.27, 1.48, 1.68, 1.85, 2.01], 0.02, unit="s"
)
period_squared = period**2

fit = polynomial_fit(length, period_squared)
gravity = 4 * np.pi**2 / fit.coefficients[0]

print(f"Estimated g: {gravity:.2f} m/s²")
print(f"Reduced chi-squared: {fit.reduced_chi_squared:.2f}")

apply_theme(preset="paper")
fig = scatter_with_fit(
    length,
    period_squared,
    title="A simple pendulum",
    xlabel="Length (m)",
    ylabel="Period squared (s²)",
    label="Measurements",
)
finish_plot(fig, filename="pendulum_gravity.png", dpi=180, show=True)
```

## Where to go next

| If you want to... | Read... |
| --- | --- |
| understand measurement arithmetic | [Measurement](measurement.html) |
| choose a plot for another data shape | [Plotting](plotting.html) |
| fit a nonlinear model | [Fitting](fitting.html) |
| prepare a figure for paper or slides | [Styling](styling.html) |
| compare complete analyses | [Worked examples](../examples/) |
