---
title: Reference
nav_index: 1
---

# OctoPy reference

This reference describes the OctoPy {{ site.octopy_version }} API. Each page covers one
module, with examples, parameters, and return values.

<a class="start-here-card" href="introduction.html">
  <span>NEW TO OCTOPY?</span>
  <strong>Follow a pendulum experiment from raw readings to a saved plot.</strong>
  <b>Start the introduction →</b>
</a>

| Module | What it covers |
| --- | --- |
| [introduction](introduction.html) | One complete experiment: measurements, propagation, fitting, result, plot |
| [dimensions](dimensions.html) | SI base-dimension vectors and unit algebra |
| [dimensional analysis](dimensional-analysis.html) | Theory behind the seven-dimensional exponent representation |
| [measurement](measurement.html) | Values, uncertainties, arithmetic, physics functions, and formatting |
| [measurement mathematics](measurement-mathematics.html) | Propagation formulas, repeated measurements, and uncertainty assumptions |
| [plotting](plotting.html) | Line, distribution, field, polar, fit, residual, and Bode plots |
| [fitting](fitting.html) | Arbitrary model fits with χ², p-values, and built-in electronics models |
| [regression](regression.html) | Choosing linear, polynomial, York, and errors-in-variables regression |
| [electronics](electronics.html) | Cutoff, roll-off, resonance, time constants, rise time, and phase |
| [methods](methods.html) | Polynomial fits, fit statistics, and clustering |
| [styling](styling.html) | Theme, axes, figure layout, saving, and showing |
| [symbols](symbols.html) | Mathematical symbol lookup and printing |
| [constants](constants.html) | Scientific constants for calculations |
| [Sepia](sepia.html) | Python flowchart models with SVG and PNG rendering |

Most frequently used names are available directly from `octopy`. Other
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
  uncertainty**. Recognised unit strings and `Unit` objects support
  dimensional arithmetic and scale-aware conversion; unknown descriptive
  strings remain display-only metadata.
- Examples assume OctoPy is installed. DataFrame examples additionally
  require pandas.
