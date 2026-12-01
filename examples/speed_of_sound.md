---
title: Speed of sound
nav_order: 2
---

# Speed of sound from resonances

Read tube lengths and frequencies directly from a CSV file, then calculate
the speed of sound using `c = 2Lf / n` for an open-open tube. This simplified
model ignores end corrections. Each reading's uncertainty is propagated from
the length and frequency using `Measurement.from_csv`.

[Download the Python source]({{ '/examples/speed_of_sound.py' | relative_url }}).
[Download the CSV data]({{ '/examples/speed_of_sound_data.csv' | relative_url }}).

{% capture example_source %}{% include_relative speed_of_sound.py %}{% endcapture %}
<pre><code class="language-python">{{ example_source | escape }}</code></pre>

Keep the CSV beside the Python file when running the example. The mean is
approximately **340.0 ± 3.4 m/s**. Its uncertainty combines the individual
propagated uncertainties assuming independent readings with the error of the
mean.
