---
title: Model fitting
nav_title: Fitting
nav_order: 4
---

# Fitting data

```python
from octopy import (
    fit_data, fit_model, york_fit, ModelFit, PolynomialFit,
    exponential_decay, exponential_rise, lorentzian, gaussian, power_law, diode,
)
```

## `fit_data(x, y, model=None, degree=1, yerr=None, p0=None, *, xerr=None, bounds=(-inf, inf), maxfev=20000, print_summary=False)`

Fit data with a polynomial or a nonlinear model. This is the common fitting
entry point used by the plotting helpers.

| Parameter | Meaning |
| --- | --- |
| `x`, `y` | Data, as for the [plotting functions](plotting.html). `Measurement` values are accepted. |
| `model` | `None` for automatic selection; `"polynomial"` for a polynomial fit; `"linear"` for a first-degree polynomial; `"york"` for York straight-line regression; the name of a [built-in model](#built-in-models); or a callable `model(x, *parameters)`. |
| `degree` | Polynomial degree, default `1`. It must be `1` when using `"linear"`, `"york"`, a built-in named model, or a callable. |
| `yerr` | Positive scalar or per-point standard uncertainties in y. Treated as absolute, so they weight the fit and give a meaningful χ². When omitted, uncertainties carried by a `Measurement` `y` are inferred. |
| `xerr` | Positive scalar or per-point standard uncertainties in x. When omitted, uncertainties carried by a `Measurement` `x` are inferred. Fits that receive `xerr` account for uncertainty in the independent variable; York and polynomial errors-in-variables fits treat x and y errors as independent. |
| `p0` | Starting parameters for a named or callable nonlinear model. It is not accepted for polynomial, linear, or York fits. Built-in models estimate a starting point when `p0` is omitted. |
| `bounds` | Optional `(lower, upper)` nonlinear parameter bounds, as in `curve_fit`. |
| `maxfev` | Maximum function evaluations for a nonlinear fit. |
| `print_summary` | Print the result summary when `True`; defaults to `False`. |

**Returns:** a `PolynomialFit` for polynomial, linear, and York fits, or a
[`ModelFit`](#modelfit) for named and callable models. See
[`polynomial_fit`](methods.html#polynomial_fit) for the polynomial result.
Invalid combinations, unknown model names, invalid data and starting guesses
raise `ValueError` or `TypeError`; a nonlinear fit that does not converge raises
`RuntimeError`.

With `model=None` and `degree=1`, OctoPy selects York regression when both
x and y uncertainties are available, and ordinary polynomial fitting
otherwise. If that automatic choice is unsuitable, select `"york"`,
`"linear"`, or `"polynomial"` explicitly. See [Regression models](regression.html)
for the selection rules and examples.

```python
import numpy as np
from octopy import fit_data

t = np.linspace(0, 5e-3, 40)
v = 5.0 * np.exp(-t / 1e-3) + np.random.default_rng(0).normal(0, 0.05, t.size)
fit = fit_data(t, v, model="exponential_decay", yerr=0.05)

print(fit.parameter("tau").to_string(uncertainty_digits=1, unit="s", prefix="auto"))
print(fit.summary())
```

## `fit_model(model, x, y, yerr=None, p0=None, *, xerr=None, bounds=(-inf, inf), maxfev=20000, print_summary=False)`

The lower-level fitting function for a callable
`model(x, *parameters)`. It uses `scipy.optimize.curve_fit` when no `xerr` is
present and least squares with latent true x values when x uncertainty is
present. The model's first argument is `x`; the remaining argument names become
the parameter names in the returned `ModelFit`. It has the same `xerr`, `yerr`,
`p0`, `bounds`, `maxfev` and `print_summary` behaviour described above.

Use `fit_data` when the model may be selected by name, or when the code should
support polynomial and nonlinear fits through one interface. Use `fit_model`
when it specifically requires a callable and a `ModelFit`. Supplying `xerr`
jointly fits the model parameters and latent true x values, so both x and y
distances contribute to the residual vector.

**Returns:** a [`ModelFit`](#modelfit). Raises `ValueError` for bad data,
insufficient points (the number of points must exceed the number of
parameters), a wrong-length `p0`, or parameter uncertainties that cannot be
estimated, and `RuntimeError` if the fit does not converge.

## Error inputs and fit analysis

`Measurement`, `xerr`, and `yerr` provide standard uncertainties, not raw
rounding resolution or generic error bars. If an instrument resolution or a
percentage is your source information, convert or combine it with a
[`Measurement` initialiser](measurement.html#choosing-an-initialiser-and-describing-error)
first. Explicit `xerr` and `yerr` values override the corresponding
uncertainties inferred from `Measurement` inputs.

| Available errors | Fit behavior |
| --- | --- |
| Neither x nor y error | Unweighted least squares. Parameter covariance is estimated from residual scatter. χ²-based statistics are `None`. |
| `yerr` only | Weighted by `1 / yerr²`. Absolute covariance, χ², reduced χ², and p-value are based on the supplied y uncertainties. |
| `xerr` and `yerr` | An errors-in-variables objective includes both coordinate errors. A default linear fit selects York automatically; explicit polynomial fits and custom models use a latent-x least-squares formulation. |
| `xerr` only | x uncertainty enters a latent-x fit, but χ² statistics still require supplied y uncertainty. |

All fitting paths assume independent, pointwise errors. Shared calibration
uncertainty, covariance between x and y, and correlations between observations
are not represented. A common systematic error should be treated separately
rather than attached independently to every point.

Inspect both the fit statistics and the residual pattern:

- A reduced χ² near 1 means the size of the residuals is compatible with the
  supplied uncertainty model, provided the model is otherwise suitable.
- A value much larger than 1 can indicate an inadequate model, underestimated
  uncertainty, or both.
- A value much smaller than 1 can indicate overestimated uncertainty or
  unresolved correlation, but sparse data also matters.
- The p-value is the probability, under the fitted model and Gaussian-error
  assumptions, of a χ² at least as large as that observed.
- R² is an unweighted, vertical-residual measure. It says nothing about
  uncertainty or about systematic structure in residuals.

For the ordinary y-only or unweighted curve-fitting paths, missing y
uncertainty means parameter uncertainty is estimated from residual scatter.
Across all fit types, `chi_squared`, `reduced_chi_squared`, and `p_value` are
`None` without `yerr`. An x-only errors-in-variables fit therefore constrains
the fit with x uncertainty but does not provide absolute χ² analysis.

## `PolynomialFit`

Results returned for polynomial and linear fits are described below. See
[`polynomial_fit` and `linear_fit`](methods.html#polynomial_fit) for their
function signatures.

| Attribute or method | Meaning |
| --- | --- |
| `coefficients` | An array-like `Measurement` containing coefficients from highest power to constant. Its `value` attribute provides the numeric array; indexing and iteration also return numeric coefficient values. Read standard uncertainties from `uncertainties` or from entries in `parameters`. |
| `uncertainties` | One-sigma standard uncertainties for the coefficients, or `None` when no covariance is available. |
| `covariance` | Coefficient covariance matrix, or `None` when it cannot be estimated. |
| `coefficient_units` | Units corresponding to the descending-power coefficients. |
| `parameters` | Dict mapping a linear fit's `m` and `c`, or higher-order `c0`, `c1`, … coefficients, to unit-aware `Measurement` objects. |
| `slope` | Unit-aware `Measurement` for the slope of a linear fit. Raises `ValueError` for other degrees. |
| `intercept` | Unit-aware `Measurement` for the intercept of a linear fit. Raises `ValueError` for other degrees. |
| `predict(x)` | Evaluate the fitted polynomial at `x`. |
| `residuals` | Observed minus predicted, in input order. |
| `dof` | Points minus fitted parameters. |
| `chi_squared`, `reduced_chi_squared`, `p_value` | χ² statistics. `chi_squared` is `None` without `yerr`; reduced χ² and the p-value also require positive degrees of freedom. |
| `r_squared` | Unweighted R², or `None` when all y values are equal. |
| `summary()` / `print_summary()` | Return or print coefficient measurements and available fit statistics. |

Prefer `slope` and `intercept`, or entries from `parameters`, when a calculation
must retain coefficient uncertainty and units:

```python
from octopy import polynomial_fit

fit = polynomial_fit([0, 1, 2], [1, 3, 5])
print(fit.slope)
print(fit.intercept)
```

## `ModelFit`

| Attribute or method | Meaning |
| --- | --- |
| `names`, `values`, `uncertainties` | Parameter names, best-fit values in an array-like `Measurement`, and one-sigma uncertainties. |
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
agree with the data within that statistical model. Much larger than 1 suggests
a poor model or underestimated errors; much smaller than 1 suggests
overestimated errors. The
`fit_statistics(fit)` helper (in `octopy.fitting`) returns the statistics
lines used by `summary()`, for any `ModelFit` or `PolynomialFit`.

## `york_fit(x, y, yerr=None, *, xerr=None, max_iterations=100, tolerance=1e-12, print_summary=False)`

Fit a straight line while accounting for independent uncertainty in both
coordinates. `xerr` and `yerr` are required, either explicitly or through
`Measurement` inputs, and must be positive scalar or per-point standard
uncertainties. The return value is a `PolynomialFit`, so its `slope`,
`intercept`, `parameters`, covariance, residuals, and statistics use the same
interface as a polynomial fit.

York regression iterates because the effective weight depends on the current
slope:

```text
wᵢ = 1 / (σ_yᵢ² + m² σ_xᵢ²)
```

This converts x uncertainty into an equivalent y-direction contribution for
the linear relation. It is most useful for calibration and other straight-line
problems where both coordinates are uncertain and their point errors are
independent. A York fit needs at least three points and at least two distinct
x values. It is not a replacement for a correlated-error or nonlinear
errors-in-variables model.

```python
from octopy import Measurement, fit_data, york_fit

x = Measurement([0.5, 1.0, 1.5, 2.0], 0.02, unit="m")
y = Measurement([1.1, 2.0, 3.2, 3.9], 0.10, unit="s")

# These select York explicitly and through the fit_data name.
direct = york_fit(x, y)
same = fit_data(x, y, model="york")

# With degree=1, this default form also selects York when both errors exist.
automatic = fit_data(x, y)
```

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
