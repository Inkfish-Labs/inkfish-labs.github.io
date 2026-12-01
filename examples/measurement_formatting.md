---
title: Measurement formatting
nav_order: 1
---

# Measurement formatting

Create a known pressure estimate, format it with SI prefixes, and propagate
its uncertainty through arithmetic. Then summarize repeated time readings with
`from_samples`. Display prefixes affect formatting only; the pressure remains
stored in pascals.

[Download the Python source]({{ '/examples/measurement_formatting.py' | relative_url }}).

{% capture example_source %}{% include_relative measurement_formatting.py %}{% endcapture %}
<pre><code class="language-python">{{ example_source | escape }}</code></pre>

The final pressure result is `4.000 ± 0.200 MPa`. For the repeated time values,
the default uncertainty is the standard error of their mean. See the
[measurement reference]({{ '/docs/measurement.html' | relative_url }}) for
the difference between a known estimate and repeated samples.
