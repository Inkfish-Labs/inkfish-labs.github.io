---
title: Measurements and uncertainty
nav_title: Measurement
nav_order: 2
---

# Measurements and uncertainty

```python
from octopy import Measurement
```

`Measurement` stores a numeric value or array and, optionally, its absolute
standard uncertainty. Values and uncertainties are read-only NumPy arrays,
including zero-dimensional arrays for scalar inputs. Arithmetic assumes
independent quantities and propagates uncertainties in quadrature; repeated
use of the same quantity or correlated errors requires a covariance-aware
analysis.

For the propagation formulas, statistical derivations, and a fuller discussion
of these limitations, see
[Measurement mathematics and assumptions](measurement-mathematics.html).

## Choosing an initialiser and describing error

Every uncertainty passed to `Measurement` is an **absolute standard
uncertainty** (one standard deviation) unless a parameter explicitly converts
another form. It is
not a confidence interval, tolerance, or arbitrary "error bar size". The
different kinds of input answer different questions:

| Input | Meaning in OctoPy | Typical use |
| --- | --- | --- |
| `uncertainty` | Absolute standard uncertainty, in the same units as `value`. | A value-and-error estimate already calculated by you or supplied by an instrument. |
| `relative` | Fractional standard uncertainty; `0.02` means 2% and becomes `0.02 * abs(value)`. | Calibration or manufacturer specifications stated as a percentage. |
| `granularity` | An additional absolute standard uncertainty caused by finite reading resolution. It is already a standard uncertainty, not the display resolution itself. | A ruler, voltmeter, timer, or other instrument with a quantised reading. |
| `standard_error` (from `from_samples`) | Sample standard deviation divided by √n: uncertainty in the estimated mean. | Reporting the mean of independent repeated readings. |
| `standard_deviation` (from `from_samples`) | Sample standard deviation: spread of the individual readings. | Summarising individual-reading variation rather than uncertainty in their mean. |
| `None` | No uncertainty supplied or estimated. | Values whose uncertainty is unknown or unavailable. This does **not** mean exact. |
| `0` | Uncertainty explicitly declared to be zero. | A value treated as exact under the model. Use sparingly for measured data. |

Independent uncertainty components are combined in quadrature. For a
repeated sample, granularity is combined with either the standard error or
standard deviation selected by `uncertainty`.

Granularity needs an uncertainty model. If a digital reading is uniformly
distributed across a rounding interval of width $$q$$, for example, its
standard uncertainty is $$\frac{q}{\sqrt{12}}$$. Pass that converted value, not
`granularity=q`, unless your instrument's model defines $$q$$ itself as a
standard uncertainty. Manufacturer accuracy, expanded uncertainty, tolerance,
and maximum-error specifications may need conversion before use; do not mix
them blindly with standard uncertainties.

Choose the initialiser that starts closest to what you actually know:

| Situation | Prefer |
| --- | --- |
| You already know the final absolute uncertainty. | `Measurement(value, uncertainty)` |
| You have absolute, percentage, and/or granularity contributions to combine. | `Measurement.from_estimate(...)` |
| You have repeated raw readings and want their mean and standard error. | `Measurement.from_samples(...)` |
| Your values and uncertainty columns are in a DataFrame or CSV. | `Measurement.from_dataframe(...)` or `Measurement.from_csv(...)` |
| You are unpacking numeric data from code that does not yet know its uncertainty. | Construct with `uncertainty=None`, then keep that missing state explicit. |

## `Measurement(value, uncertainty=None, unit=None, prefix=None)`

Create a scalar or array-valued measurement.

| Parameter | Meaning |
| --- | --- |
| `value` | Finite number or array-like of finite numbers. |
| `uncertainty` | Non-negative finite absolute standard uncertainty, broadcastable to the shape of `value`; `None` means unknown. |
| `unit` | Optional unit string or `Unit`. Recognised physical unit strings are parsed and support dimensional arithmetic; unrecognised strings remain display-only labels. |
| `prefix` | Optional SI prefix name or symbol, such as `"mega"` or `"M"`; requires a unit and scales the display only. |

**Returns:** a `Measurement`. Non-finite values or uncertainties, negative
uncertainties, empty unit labels, and invalid prefixes raise `ValueError`.

```python
from octopy import Measurement

pressure = Measurement(2_000_000, 100_000, unit="Pa", prefix="mega")
print(pressure)  # 2.000 ± 0.100 MPa
```

## `Measurement.from_estimate(value, uncertainty=None, *, relative=None, granularity=None, unit=None, prefix=None)`

Create a measurement from an already known value and its uncertainty. The
absolute, fractional-relative, and granularity uncertainties are combined in
quadrature. Use the direct constructor for a value with one absolute
uncertainty; use this factory when you want to combine uncertainty components.

| Parameter | Meaning |
| --- | --- |
| `value` | Finite number or array-like. |
| `uncertainty` | Optional absolute standard uncertainty. |
| `relative` | Optional fractional uncertainty: `0.02` means 2%, not 0.02%. |
| `granularity` | Optional absolute standard uncertainty due to instrument granularity. Convert a raw resolution to an appropriate standard uncertainty first. |
| `unit`, `prefix` | Optional unit metadata and display prefix, as for the constructor. |

All uncertainty components must be finite, non-negative, and broadcastable to
the value shape. **Returns:** a `Measurement`; its uncertainty is `None` if no
components were provided.

```python
from octopy import Measurement

length = Measurement.from_estimate(
    2.0, uncertainty=0.1, relative=0.02, granularity=0.01, unit="m"
)
print(length)
```

`from_pm(...)` is a backwards-compatible alias for `from_estimate(...)`.

## `Measurement.from_samples(samples, *, axis=None, uncertainty="standard_error", granularity=None, unit=None, prefix=None)`

Summarise repeated observations with their arithmetic mean and an uncertainty
estimated from their sample spread.

| Parameter | Meaning |
| --- | --- |
| `samples` | Finite observations, as a scalar sequence or array. |
| `axis` | Axis over which to calculate the mean and spread; `None` uses all elements. |
| `uncertainty` | `"standard_error"` (default) reports the sample standard deviation (`ddof=1`) divided by `sqrt(n)`; `"standard_deviation"` reports the sample spread of individual readings. |
| `granularity` | Optional absolute standard uncertainty, combined in quadrature with the calculated spread. |
| `unit`, `prefix` | Optional unit metadata and display prefix, as for the constructor. |

**Returns:** a `Measurement` of the mean. At least two observations along the
selected axis are required. Invalid uncertainty modes raise `ValueError`.

```python
from octopy import Measurement

time = Measurement.from_samples([1.2, 1.3, 1.4], unit="s")
spread = Measurement.from_samples(
    [1.2, 1.3, 1.4], uncertainty="standard_deviation", unit="s"
)
print(time)
print(spread)
```

For compatibility, `from_stdev(samples, *, axis=None, mean_error=False,
granularity=None, unit=None, prefix=None)` remains available. It maps
`mean_error=True` to `"standard_error"` and `False` to
`"standard_deviation"`; new code should use `from_samples` to make the
reported uncertainty explicit.

## `Measurement.from_dataframe(frame, value, *, uncertainty=None, relative=None, granularity=None, unit=None, prefix=None)`

Read values and uncertainty components from DataFrame columns. Column selectors
may be exact header names or zero-based integer positions (negative positions
count from the end). Pandas is included as an OctoPy dependency.

| Parameter | Meaning |
| --- | --- |
| `frame` | A pandas DataFrame. |
| `value` | Header name or integer position of the values column. |
| `uncertainty` | Optional header name or integer position of an absolute uncertainty column. |
| `relative` | Optional header name or integer position of a fractional relative uncertainty column. |
| `granularity` | Optional absolute standard uncertainty value or array; not a column name. |
| `unit`, `prefix` | Optional unit metadata and display prefix, as for the constructor. |

**Returns:** a `Measurement` as produced by `from_estimate`. Normal column
lookup and validation errors are propagated.

```python
import pandas as pd
from octopy import Measurement

frame = pd.DataFrame({"distance": [1.0, 2.0], "error": [0.1, 0.2]})
distance = Measurement.from_dataframe(frame, "distance", uncertainty="error")
print(distance)
```

## `Measurement.from_csv(source, value, *, uncertainty=None, relative=None, granularity=None, unit=None, prefix=None, **read_csv_kwargs)`

Read a CSV file and build a measurement from selected columns. Column selectors
and uncertainty handling are the same as for `from_dataframe`; extra keyword
arguments are forwarded to `pandas.read_csv`.

```python
from octopy import Measurement

distance = Measurement.from_csv("experiment.csv", 1, uncertainty=-1, unit="m")
semicolon_data = Measurement.from_csv(
    "semicolon.csv", "distance", uncertainty="error", unit="m", sep=";"
)
```

`source` may be a path or a file-like object. Pandas `read_csv` options such
as `sep` are passed through unchanged.
**Returns:** a `Measurement` as produced by `from_dataframe`; file-reading,
column lookup, and validation errors are propagated.

## `mean(*, axis=None)`

Calculate the arithmetic mean of the values and return a `Measurement` whose
standard uncertainty combines the standard error of the mean and, when
available, the propagated uncertainties of the individual values:

```
mean = sum(xᵢ) / N
combined uncertainty = sqrt((s / sqrt(N))² + (sqrt(sum(uᵢ²)) / N)²)
```

Here `s` is the sample standard deviation (`ddof=1`) and `uᵢ` are the individual
absolute standard uncertainties.

| Parameter | Meaning |
| --- | --- |
| `axis` | Axis over which to calculate the mean; `None` uses all elements. At least two values are required along the chosen axis. |

**Returns:** a new `Measurement` with the mean, combined uncertainty, and
the original display unit and prefix. If the input has no supplied
uncertainties, the result reports the standard error only; this does not
establish that the individual measurements were exact.

This calculation assumes independent individual uncertainties and treats the
standard error and propagated uncertainties as independent contributions.
Observed scatter may already include the same measurement noise; adding both
can double-count it. Shared calibration or systematic uncertainties are
correlated and are not represented by this formula.

```python
from octopy import Measurement

readings = Measurement([340, 344, 336], [2, 2, 2], unit="m/s")
print(readings.mean())
```

For a complete example deriving speed directly from CSV columns, see
[speed_of_sound.py](../examples/speed_of_sound.py).

## `relative_uncertainty()`

**Parameters:** none. **Returns:** an array containing
`uncertainty / abs(value)`, or `None` when uncertainty is absent. Raises
`ValueError` if an uncertainty is present and any value is zero.

```python
from octopy import Measurement

reading = Measurement(10, 0.5)
print(reading.relative_uncertainty())  # 0.05
```

## `set_unit(unit, prefix=None)`

Set or clear unit metadata on an existing measurement. Recognised unit strings
are parsed and participate in dimensional arithmetic; unknown strings remain
display-only labels.

| Parameter | Meaning |
| --- | --- |
| `unit` | Unit string or `Unit`, or `None` to clear the unit. Recognised strings are parsed; other non-empty strings are kept as display labels. |
| `prefix` | Optional SI prefix name or symbol; requires a unit. Omit it to clear a previously set prefix. |

**Returns:** `None`. Raises `ValueError` for an empty unit or invalid prefix.
Values are stored in the unit they were declared in; setting a prefix never
changes stored values. For example, `2_000_000` pascals with the display prefix
`"mega"` prints as `2.000 MPa`. Recognised units are compatible by dimension,
and addition/subtraction convert the right-hand operand to the left-hand unit.
Calculations with unspecified units remain allowed.

```python
from octopy import Measurement

pressure = Measurement(2_000_000, 100_000)
pressure.set_unit("Pa", "mega")
print(pressure)  # 2.000 ± 0.100 MPa
pressure.set_unit(None)
```

## `to_string(format="auto", *, decimals=3, unit=None, prefix=None, uncertainty_digits=None)`

Format a measurement without changing its stored values or display metadata.
`str(measurement)` and `print(measurement)` use the defaults and stored unit.

| Parameter | Meaning |
| --- | --- |
| `format` | `"auto"` uses scientific notation for nonzero magnitudes below `0.001` or at least `1000`; `"raw"` uses decimal notation; `"scientific"` always uses scientific notation. |
| `decimals` | Number of decimal places, including in the scientific mantissa; defaults to `3`. `None` disables rounding. |
| `unit` | Optional unit string or `Unit` overriding the stored unit. Supplying it without `prefix` omits any stored prefix. |
| `prefix` | Optional SI prefix name or symbol. With no `unit` argument, a stored unit is used. If neither argument is supplied, the stored prefix is used. `"auto"` picks the engineering prefix (k, M, m, µ, …) that suits the scale-aware value, so `Measurement(1200, 100, unit="Ω", prefix="auto")` prints `1.200 ± 0.100 kΩ`. `prefix="auto"` is also accepted by `Measurement` and `set_unit`. |
| `uncertainty_digits` | Scalar measurements with an uncertainty only. Round the uncertainty to this many significant figures and the value to the same decimal place, overriding `decimals`. `1` gives `0.04`; `2` gives `0.040`. |

**Returns:** a string containing the value, optional `±` uncertainty, and
optional prefixed unit. Scientific exponents use Unicode superscripts.
Invalid options and non-finite results from display scaling raise `ValueError`.
Value and uncertainty are formatted independently, including for arrays.

```python
from octopy import Measurement

pressure = Measurement(2_000_000, 100_000)
print(pressure.to_string(format="raw", decimals=1))  # 2000000.0 ± 100000.0
print(pressure.to_string(unit="Pa", prefix="mega"))  # 2.000 ± 0.100 MPa

resistance = Measurement(1200, 100)
print(resistance.to_string(unit="Ω", prefix="auto", uncertainty_digits=1))  # 1.2 ± 0.1 kΩ

distance = Measurement(100, 1, unit="cm")
print(distance.to_string(unit="m"))  # 1.000 ± 0.010 m
```

## `apply(function, derivative=None, *, step=1e-6)`

Apply an elementwise function to the values and propagate uncertainty to
first order, `σ_f = |f′(x)|·σ`. If no derivative is supplied, it is estimated
by central difference using `h = step * max(abs(value), 1)` for each value.

| Parameter | Meaning |
| --- | --- |
| `function` | Elementwise function applied to the values. |
| `derivative` | Optional elementwise derivative function; otherwise estimated numerically. |
| `step` | Finite-difference step scale; defaults to `1e-6`. |

**Returns:** a new `Measurement`; units are not carried over.

## Mathematical functions

```python
from octopy.measurement import sin, cos, tan, arcsin, arccos, arctan, exp, log, log10, sqrt
```

These are not exported from the package root, so they do not shadow `math` or
`numpy` names. Each accepts a number, array or `Measurement`, always returns a
`Measurement`, and propagates uncertainty to first order. Angles are in
radians. Arguments outside the function's domain, or at a point where the
derivative is not finite for an uncertain input, raise `ValueError`. For
example, `log` requires a positive value, and uncertain `arcsin` inputs must
be strictly between −1 and 1.

```python
from octopy import Measurement
from octopy.measurement import arctan, exp

phase = arctan(Measurement(2.0, 0.1))     # 1.107 ± 0.020
decay = exp(Measurement(-1.0, 0.05))
```

## Arithmetic

The operators `+`, `-`, `*`, `/`, and `**` return new measurements and
propagate supplied standard uncertainties. Scalars and broadcastable arrays
can also be operands. Addition and subtraction convert compatible units to
the left operand's unit and reject incompatible specified dimensions.
Products, quotients, and powers carry their calculated physical `Unit` when
available, but do not inherit a display prefix. If no input has an
uncertainty, the result's uncertainty is `None`. Division by a zero-valued
measurement raises `ZeroDivisionError`. An operand without a unit is allowed;
it contributes no dimensions.

```python
from octopy import Measurement

length = Measurement(4, 0.2)
time = Measurement(2, 0.1)
speed = length / time
speed.set_unit("m/s")
print(speed)
```

## `unpack_measurements(data)`

```python
from octopy.measurement import unpack_measurements
```

Extract numerical values and uncertainties for downstream code.

| Parameter | Meaning |
| --- | --- |
| `data` | A `Measurement`, an iterable of scalar measurements, or other data. |

**Returns:** `(values, uncertainties)`. For non-measurement data the result is
`(data, None)`. An iterable mixing measurements and non-measurements, or
mixing known and absent uncertainties, raises `ValueError`.

```python
from octopy import Measurement
from octopy.measurement import unpack_measurements

values, errors = unpack_measurements([Measurement(1, 0.1), Measurement(2, 0.2)])
print(values, errors)
```
