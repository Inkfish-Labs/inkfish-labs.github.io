---
title: Calibration bands
nav_order: 8
---

# A calibration with uncertainty bands

Fit a straight line to simulated sensor readings with known, independent
uncertainties. The 95% pointwise confidence band describes uncertainty in the
mean response; the wider prediction band also accounts for the scatter of a
future reading with the same uncertainty. The intervals assume a suitable
linear model and normally distributed errors.

![A calibration line with confidence and prediction bands]({{ '/examples/calibration_bands.png' | relative_url }})

[Download the Python source]({{ '/examples/calibration_bands.py' | relative_url }}).
The random seed makes the synthetic readings reproducible.

{% capture example_source %}{% include_relative calibration_bands.py %}{% endcapture %}
<pre><code class="language-python">{{ example_source | escape }}</code></pre>
