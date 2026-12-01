---
title: Filter response
nav_order: 9
---

# Explore a low-pass filter

Plot the simulated gain and phase of a first-order RC low-pass filter on a
logarithmic frequency axis. OctoPy converts the amplitude ratio to decibels
and displays the supplied gain and phase uncertainties. The dashed line marks
the interpolated half-power cutoff.

![Low-pass filter gain and phase with the cutoff marked]({{ '/examples/filter_response.png' | relative_url }})

[Download the Python source]({{ '/examples/filter_response.py' | relative_url }}).

The example uses a known 0 dB passband reference and prints a cutoff near
1 kHz and a high-frequency roll-off near −20 dB per decade. The curves are
idealised; the uncertainties illustrate how error bars are displayed.

{% capture example_source %}{% include_relative filter_response.py %}{% endcapture %}
<pre><code class="language-python">{{ example_source | escape }}</code></pre>
