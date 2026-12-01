---
title: Model fitting
nav_title: Fitting
nav_order: 4
---

# Fitting data

```python
from octopy import (
    fit_data, fit_model, ModelFit,
    exponential_decay, exponential_rise, lorentzian, gaussian, power_law, diode,
)
```

## `fit_data(x, y, model=None, degree=1, yerr=None, p0=None, *, bounds=(-inf, inf), maxfev=20000, print_summary=False)`

Fit data with a polynomial or a nonlinear model. This is the common fitting
entry point used by the plotting helpers.

| Parameter | Meaning |
| --- | --- |
| `x`, `y` | Data, as for the [plotting functions](plotting.html). `Measurement` values are accepted. |
| `model` | `None` or `"polynomial"` for a polynomial fit; `"linear"` for a first-degree polynomial; the name of a [built-in model](#built-in-models); or a callable `model(x, *parameters)`. |
| `degree` | Polynomial degree, default `1`. It must be `1` when using `"linear"`, a built-in named model, or a callable. |
| `yerr` | Positive scalar or per-point standard uncertainties. Treated as absolute, so they weight the fit and give a meaningful χ². When omitted, uncertainties carried by a `Measurement` `y` are used. |
| `p0` | Starting parameters for a named or callable nonlinear model. It is not accepted for polynomial or linear fits. Built-in models estimate a starting point when `p0` is omitted. |
| `bounds` | Optional `(lower, upper)` nonlinear parameter bounds, as in `curve_fit`. |
| `maxfev` | Maximum function evaluations for a nonlinear fit. |
| `print_summary` | Print the result summary when `True`; defaults to `False`. |

**Returns:** a `PolynomialFit` for polynomial and linear fits, or a
[`ModelFit`](#modelfit) for named and callable models. See
[`polynomial_fit`](methods.html#polynomial_fit) for the polynomial result.
Invalid combinations, unknown model names, invalid data and starting guesses
raise `ValueError` or `TypeError`; a nonlinear fit that does not converge raises
`RuntimeError`.

Without `yerr`, parameter uncertainties are scaled to the scatter of the
residuals and `chi_squared`, `reduced_chi_squared` and `p_value` are `None`.
The fit does not account for uncertainty in x or for correlated errors.

```python
import numpy as np
from octopy import fit_data

t = np.linspace(0, 5e-3, 40)
v = 5.0 * np.exp(-t / 1e-3) + np.random.default_rng(0).normal(0, 0.05, t.size)
fit = fit_data(t, v, model="exponential_decay", yerr=0.05)

print(fit.parameter("tau").to_string(uncertainty_digits=1, unit="s", prefix="auto"))
print(fit.summary())
```

## `fit_model(model, x, y, yerr=None, p0=None, *, bounds=(-inf, inf), maxfev=20000, print_summary=False)`

The lower-level fitting function for a callable
`model(x, *parameters)`, using `scipy.optimize.curve_fit`. The model's
first argument is `x`; the remaining argument names become the parameter
names in the returned `ModelFit`. It has the same `yerr`, `p0`, `bounds`,
`maxfev` and `print_summary` behaviour described above.

Use `fit_data` when the model may be selected by name, or when the code should
support polynomial and nonlinear fits through one interface. Use `fit_model`
when it specifically requires a callable and a `ModelFit`.

**Returns:** a [`ModelFit`](#modelfit). Raises `ValueError` for bad data,
insufficient points (the number of points must exceed the number of
parameters), a wrong-length `p0`, or parameter uncertainties that cannot be
estimated, and `RuntimeError` if the fit does not converge.

## `ModelFit`

| Attribute or method | Meaning |
| --- | --- |
| `names`, `values`, `uncertainties` | Parameter names, best-fit values and one-sigma uncertainties. |
| `covariance` | Parameter covariance matrix. |
| `parameters` | Dict of parameter name to `Measurement`. |
| `parameter(name)` | One parameter as a `Measurement`; an unknown name raises `ValueError`. |
| `predict(x)` | Model evaluated at `x` with the fitted parameters. |
| `residuals` | Observed minus predicted, in input order. |
| `dof` | Points minus parameters. |
| `chi_squared`, `reduced_chi_squared`, `p_value` | χ², χ²/dof, and the probability of a χ² at least this large by chance. `None` without `yerr`. |
| `r_squared` | Unweighted R², or `None` when all y values are equal. |
| `summary()` | Multi-line text of the parameters (rounded to their uncertainties) and statistics. |
| `print_summary()` | Print the same summary. |

A reduced χ² near 1 and a moderate p-value mean the model and uncertainties
agree with the data. Much larger than 1 suggests a poor model or underestimated
errors; much smaller than 1 suggests overestimated errors. The
`fit_statistics(fit)` helper (in `octopy.fitting`) returns the statistics
lines used by `summary()`, for any `ModelFit` or `PolynomialFit`.

## Built-in models

| Model | Formula | Typical use |
| --- | --- | --- |
| `exponential_decay(t, amplitude, tau, offset)` | `offset + amplitude·exp(−t/tau)` | RC discharge. |
| `exponential_rise(t, amplitude, tau, offset)` | `offset + amplitude·(1 − exp(−t/tau))` | RC charging. |
| `lorentzian(x, amplitude, center, width, offset)` | `offset + amplitude·(width/2)² / ((x−center)² + (width/2)²)` | Resonance curves; `width` is the FWHM, so Q = `center / width`. |
| `gaussian(x, amplitude, mean, sigma, offset)` | `offset + amplitude·exp(−(x−mean)²/(2σ²))` | Peaks and noise distributions. |
| `power_law(x, coefficient, exponent)` | `coefficient·x**exponent` | Scaling laws. |
| `diode(voltage, i_s, n_vt)` | `i_s·(exp(voltage/n_vt) − 1)` | Shockley diode I–V; `n_vt` is the ideality factor times kT/q. |

Any other function works too. Give a starting guess for it:

```python
import numpy as np
from octopy import fit_data

def damped_sine(t, amplitude, decay, omega, phase):
    return amplitude * np.exp(-decay * t) * np.sin(omega * t + phase)

fit = fit_data(
    t, y, model=damped_sine, yerr=0.02, p0=[1.0, 0.5, 20.0, 0.0]
)
```

To plot a fit and its residuals in one step, pass `model=` to
[`scatter_with_fit` or `scatter_with_residuals`](plotting.html).
