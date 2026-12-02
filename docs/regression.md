---
title: Regression models
nav_title: Regression
nav_order: 13
---

# Regression models

Regression estimates parameters in a chosen relationship between an
independent variable `x` and an observed response `y`. OctoPy separates the
choice of relationship from the choice of error model:

| Data/model choice | Use |
| --- | --- |
| Straight line, x treated as exact or `xerr` supplied only for a general errors-in-x formulation | `model="linear"` or `linear_fit(...)` |
| Straight line with uncertainty in both coordinates | `model="york"` or `york_fit(...)` |
| Polynomial of degree 1 or more | `model="polynomial"` plus `degree`, or `polynomial_fit(...)` |
| Exponential, peak, power law, diode, or another known nonlinear relationship | A named model or a callable passed to `fit_model(...)` |
| Let OctoPy choose for a first-degree fit | `fit_data(x, y)` |

For a detailed function and result reference, see [Fitting](fitting.html).
For constructing the uncertainty inputs, start with
[Choosing a Measurement initialiser](measurement.html#choosing-an-initialiser-and-describing-error).

## Default selection with `fit_data`

`fit_data` is usually the shortest entry point:

```python
from octopy import Measurement, fit_data

x = Measurement([0.5, 1.0, 1.5, 2.0], 0.02, unit="m")
y = Measurement([1.1, 2.0, 3.2, 3.9], 0.10, unit="s")

fit = fit_data(x, y)
print(fit.slope)
print(fit.intercept)
```

When `model` is omitted and `degree=1`, `fit_data` uses York regression if both
x and y uncertainties are available. Otherwise it uses the polynomial route.
Explicit x or y error arguments work the same way as uncertainties attached to
`Measurement` objects, and explicit arguments override inferred ones.

If the choice matters to the analysis, make it visible:

```python
line = fit_data(x, y, model="linear")       # first-degree polynomial path
line_xy = fit_data(x, y, model="york")     # York straight-line path
curve = fit_data(x, y, model="polynomial", degree=2)
```

## Models and parameter results

Polynomial and York fits return `PolynomialFit`. A linear result exposes
`slope` and `intercept` as unit-aware `Measurement` objects:

```python
slope = fit.slope
intercept = fit.intercept
```

Higher-degree polynomial coefficients are ordered from the highest power down
to the constant. Named and callable nonlinear models return `ModelFit`; its
parameter names come from the function signature and are available through
`fit.parameters` or `fit.parameter(name)`.

Built-in nonlinear models include exponential decay and rise, Lorentzian and
Gaussian peaks, power laws, and the Shockley diode relation. Use a callable
when none of those describes the physics:

```python
import numpy as np
from octopy import fit_model

def delayed_decay(t, amplitude, tau, delay):
    return amplitude * np.exp(-(t - delay) / tau)

fit = fit_model(
    delayed_decay,
    t,
    counts,
    yerr=count_error,
    p0=[100.0, 3.0, 0.0],
)
```

## York regression

York regression is designed for a straight line when independent standard
uncertainties are present in both coordinates. It iterates toward a slope
because the weight of point \(i\) depends on the slope \(m\):

$$
w_i=\frac{1}{\sigma_{y,i}^2+m^2\sigma_{x,i}^2}.
$$

Thus a large x uncertainty matters more for a steep line, where a horizontal
displacement produces a larger vertical change. OctoPy requires positive
`xerr` and `yerr` values (or equivalent `Measurement` uncertainties) and at
least three points with distinct x values. The returned covariance provides
one-standard-uncertainty slope and intercept values through the usual
`PolynomialFit` interface.

Choose York over an ordinary y-only linear fit when uncertainty in x is
non-negligible and the errors in x and y are independent at each point. It
still does not model:

- curvature or another nonlinear relationship;
- covariance between the x and y errors at one point;
- correlation or a shared systematic calibration among different points;
- robust loss for outliers; or
- an asymmetric or bounded error distribution.

For nonlinear models, passing `xerr` uses a general errors-in-variables fit
with latent true x values. That is a different numerical method from the
iterative York straight-line algorithm.

## Error analysis

Fit results should be judged as a model plus an uncertainty model. Supplying
`yerr` makes χ² meaningful:

$$
\chi^2=\sum_i\left(\frac{y_i-f(x_i)}{\sigma_{y,i}}\right)^2
$$

for a fit using y errors alone. With errors in both variables, the objective
also includes the x displacement; York expresses that in an effective weight.

Read the available statistics together:

| Result | Interpretation |
| --- | --- |
| `chi_squared` and `dof` | Total discrepancy on the chosen error scale and the model degrees of freedom. |
| `reduced_chi_squared` | χ² divided by degrees of freedom; near 1 suggests compatible residual scatter and supplied errors. |
| `p_value` | Tail probability under the fitted model and chi-squared assumptions. Small values suggest a poor model/error description; they are not a direct probability that the model is true. |
| `residuals` | Observed minus fitted response. Plot these against x or predicted y to look for curvature, drift, or grouped errors. |
| `r_squared` | Unweighted explained variation. It is useful for a quick scale comparison but does not replace χ² when uncertainties exist. |
| Parameter uncertainties | One-standard-uncertainty estimates from the fit covariance, conditional on the selected model and error assumptions. |

Without `yerr`, χ² and its related values are `None`. The ordinary curve-fit
paths estimate covariance from residual scatter instead of an externally
supplied absolute error scale. This is why a well-resolved fit plot can still
lack enough information for a claim about experimental accuracy.

For the implementation details and complete interpretation, see
[Error inputs and fit analysis](fitting.html#error-inputs-and-fit-analysis).