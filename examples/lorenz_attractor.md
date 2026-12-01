---
title: Lorenz attractor
nav_order: 6
---

# The Lorenz attractor

The figure on the home page traces a solution to the Lorenz equations with
σ = 10, ρ = 28 and β = 8/3. These deterministic equations can produce
chaotic trajectories: small changes in the starting point eventually lead to
very different paths. The first 2,000 integration steps are omitted so the
figure focuses on the attractor.

![The Lorenz attractor rendered as a colourful 3D trajectory]({{ '/inkfish-chaos.png' | relative_url }})

[Download the Python source]({{ '/examples/lorenz_attractor.py' | relative_url }}).

The script uses fourth-order Runge–Kutta integration with NumPy and a
coloured 3D line collection from Matplotlib. OctoPy provides the theme and
plot finishing; the 3D rendering and integration are Matplotlib and NumPy
features, rather than dedicated OctoPy plotting functions. Run it from the
directory where you want the PNG and SVG to be saved.

{% capture example_source %}{% include_relative lorenz_attractor.py %}{% endcapture %}
<pre><code class="language-python">{{ example_source | escape }}</code></pre>
