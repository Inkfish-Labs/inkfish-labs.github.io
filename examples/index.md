---
title: Examples
nav_order: 0
---

# Example gallery

These complete programs combine measurements, uncertainty, fitting, and
plotting. The datasets are illustrative; replace them with your own readings.
Every card opens a walkthrough with copyable code and a downloadable Python
file.

<div class="example-gallery">
  <a class="gallery-card" href="{{ '/examples/measurement_formatting.html' | relative_url }}">
    <div class="gallery-card-visual gallery-placeholder" aria-hidden="true">
      <span>4.000 ± 0.200</span><strong>MPa</strong><small>uncertainty, carried through</small>
    </div>
    <div class="gallery-card-copy">
      <span>MEASUREMENTS / UNCERTAINTY</span>
      <h2>Measurement formatting <b>↗</b></h2>
      <p>Attach uncertainty, propagate it through arithmetic, and choose useful units.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/hookes_law.html' | relative_url }}">
    <div class="gallery-card-visual">
      <img src="{{ '/examples/hookes_law.png' | relative_url }}" alt="Force measurements fitted against spring extension with a residual panel" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>FITTING / MECHANICS</span>
      <h2>Hooke's law <b>↗</b></h2>
      <p>Fit a spring constant and use residuals to evaluate a linear model.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/pendulum_gravity.html' | relative_url }}">
    <div class="gallery-card-visual">
      <img src="{{ '/examples/pendulum_gravity.png' | relative_url }}" alt="Pendulum period squared plotted against length with a fitted line" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>LINEARISATION / GRAVITY</span>
      <h2>Pendulum gravity <b>↗</b></h2>
      <p>Linearise a physical relationship and extract gravitational acceleration.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/speed_of_sound.html' | relative_url }}">
    <div class="gallery-card-visual gallery-placeholder gallery-wave" aria-hidden="true">
      <div>∿∿∿∿∿</div><span>340.0 ± 3.4</span><strong>m/s</strong><small>calculated from CSV readings</small>
    </div>
    <div class="gallery-card-copy">
      <span>CSV DATA / WAVES</span>
      <h2>Speed of sound <b>↗</b></h2>
      <p>Calculate directly from tube readings, then combine independent measurements.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/radioactive_decay.html' | relative_url }}">
    <div class="gallery-card-visual">
      <img src="{{ '/examples/radioactive_decay.png' | relative_url }}" alt="Radioactive counts with Poisson error bars and an exponential decay model" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>ERROR BARS / DECAY</span>
      <h2>Radioactive decay <b>↗</b></h2>
      <p>Compare observations with a chosen model using Poisson errors.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/filter_response.html' | relative_url }}">
    <div class="gallery-card-visual">
      <img src="{{ '/examples/filter_response.png' | relative_url }}" alt="Low-pass filter gain and phase on linked Bode axes" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>ELECTRONICS / FREQUENCY</span>
      <h2>Filter response <b>↗</b></h2>
      <p>Read gain and phase on linked Bode axes and mark the measured cutoff.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/resonance_fit.html' | relative_url }}">
    <div class="gallery-card-visual">
      <img src="{{ '/examples/resonance_fit.png' | relative_url }}" alt="A fitted resonance peak with residuals beneath it" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>NONLINEAR FIT / RESONANCE</span>
      <h2>Resonance fitting <b>↗</b></h2>
      <p>Fit a nonlinear peak and inspect the parameters, residuals, and quality factor.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/calibration_bands.html' | relative_url }}">
    <div class="gallery-card-visual">
      <img src="{{ '/examples/calibration_bands.png' | relative_url }}" alt="A calibration line with confidence and prediction bands" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>REGRESSION / CONFIDENCE</span>
      <h2>Calibration bands <b>↗</b></h2>
      <p>Distinguish confidence and prediction intervals around a calibration fit.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/collatz_conjecture.html' | relative_url }}">
    <div class="gallery-card-visual">
      <img src="{{ '/examples/collatz_conjecture.png' | relative_url }}" alt="Thousands of Collatz paths branching away from the 4-2-1 cycle" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>NUMBER THEORY / PATHS</span>
      <h2>Collatz paths <b>↗</b></h2>
      <p>Turn repeated arithmetic into thousands of paths converging on one cycle.</p>
    </div>
  </a>
  <a class="gallery-card" href="{{ '/examples/lorenz_attractor.html' | relative_url }}">
    <div class="gallery-card-visual gallery-card-dark">
      <img src="{{ '/inkfish-chaos.png' | relative_url }}" alt="A colourful trajectory around the two lobes of the Lorenz attractor" loading="lazy">
    </div>
    <div class="gallery-card-copy">
      <span>SIMULATION / CHAOS</span>
      <h2>Lorenz attractor <b>↗</b></h2>
      <p>Simulate a differential system and style its three-dimensional trajectory.</p>
    </div>
  </a>
</div>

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
