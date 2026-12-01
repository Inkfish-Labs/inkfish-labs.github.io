---
title: Resonance fitting
nav_title: Resonance fit
nav_order: 7
---

# Fit a resonance peak

Simulated measurements reveal a resonance near 1 kHz. Fit OctoPy's
Lorentzian model with known, independent response uncertainties, then inspect
the residuals for structure the model misses. The fitted center divided by
the full width at half maximum gives the quality factor.

![A fitted resonance peak above its residuals]({{ '/examples/resonance_fit.png' | relative_url }})

[Download the Python source]({{ '/examples/resonance_fit.py' | relative_url }}).

The random seed makes the synthetic data reproducible. The program prints a
fit summary and the estimated quality factor; the plot repeats the fit with
the same inputs so that the residual panel corresponds to that model.
Frequency uncertainty is not included in the fit.

{% capture example_source %}{% include_relative resonance_fit.py %}{% endcapture %}
<pre><code class="language-python">{{ example_source | escape }}</code></pre>
