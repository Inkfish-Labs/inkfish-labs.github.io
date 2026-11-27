---
title: Reference
---

# LabPlotLib reference

This reference describes the LabPlotLib 0.8.0 API. Each page covers one
module, with examples, parameters, and return values.

| Module | What it covers |
| --- | --- |
| [dimensions](dimensions.html) | SI base-dimension vectors and unit algebra |
| [measurement](measurement.html) | Values, uncertainties, arithmetic, physics functions, and formatting |
| [plotting](plotting.html) | Line plots, fits, error bars, residuals, and Bode plots |
| [fitting](fitting.html) | Arbitrary model fits with χ², p-values, and built-in electronics models |
| [electronics](electronics.html) | Cutoff, roll-off, resonance, time constants, rise time, and phase |
| [methods](methods.html) | Polynomial fits, fit statistics, and clustering |
| [styling](styling.html) | Theme, axes, figure layout, saving, and showing |
| [symbols](symbols.html) | Mathematical symbol lookup and printing |
| [constants](constants.html) | Scientific constants for calculations |

Most frequently used names are available directly from `labplotlib`. Other
functions shown with module imports are available from their respective modules.
See the [measurement example](../examples/measurement_formatting.py) for a
complete runnable program, and the [speed-of-sound example](../examples/speed_of_sound.py)
for a DataFrame-based calculation of a mean with uncertainty.

## Conventions

- Parameters after `*` in a signature must be supplied by keyword.
- Plotting helpers return a Matplotlib `Figure`; they do not call `show()` by
  default. When neither saving nor showing, they leave figure layout to the
  caller.
- A `Measurement` stores a value and an optional **absolute standard
  uncertainty**. Pass a `Unit` for dimensional arithmetic; string units remain
  display-only metadata.
- Examples assume LabPlotLib is installed. DataFrame examples additionally
  require pandas.
