---
title: Examples
nav_order: 0
---

# OctoPy examples

These complete programs combine measurements, uncertainty, fitting, and
plotting. The datasets are illustrative; replace them with your own readings.
Every page includes copyable code and a downloadable Python file.

| Example | Lesson | What you produce |
| --- | --- | --- |
| [Measurement formatting](measurement_formatting.html) | Attach uncertainty, propagate it, and choose useful units | Formatted measurements ready to report |
| [Hooke's law](hookes_law.html) | Fit a slope and use residuals to evaluate a linear model | A spring constant, intercept, fit statistic, and diagnostic plot |
| [Pendulum gravity](pendulum_gravity.html) | Linearise a physical relationship and extract a result | An estimate of gravitational acceleration |
| [Speed of sound](speed_of_sound.html) | Calculate directly from CSV columns and combine measurements | A speed of sound with propagated uncertainty |
| [Radioactive decay](radioactive_decay.html) | Compare observations with a chosen model using Poisson errors | A model overlay with error bars |
| [Filter response](filter_response.html) | Read gain and phase on linked Bode axes | A filter response and measured cutoff estimate |
| [Resonance fitting](resonance_fit.html) | Fit a nonlinear peak and inspect its residuals | Resonance parameters, fit statistics, and a two-panel figure |
| [Calibration bands](calibration_bands.html) | Distinguish confidence and prediction intervals | A calibration fit with two uncertainty bands |
| [Collatz conjecture paths](collatz_conjecture.html) | Turn repeated arithmetic into a geometric tree | Thousands of paths converging on one cycle |
| [Lorenz attractor](lorenz_attractor.html) | Simulate a differential system and style a 3D trajectory | A styled chaotic-attractor figure |

## Running the examples

The examples target the current OctoPy {{ site.octopy_version }} source and include the new
`Measurement.from_estimate`, `Measurement.from_samples`, and
`Measurement.from_csv` APIs, which may not be in the latest PyPI release yet.
Install the published package with:

```shell
python -m pip install inkfish-octopy
```

To use the current source APIs, clone the
[OctoPy repository](https://github.com/inkfish-labs/octopy) and run
`python -m pip install .` from its root. Pandas is an OctoPy dependency. The
speed-of-sound example also uses the accompanying CSV data file; download both
files beside one another, then run the Python file using `python filename.py`.
The plotting examples save a PNG in the working directory and display the plot
when run with an interactive Matplotlib backend.

Measurement formatting uses Unicode symbols; on Windows, use a UTF-8 terminal
or run Python with `-X utf8` if your terminal cannot display them.
