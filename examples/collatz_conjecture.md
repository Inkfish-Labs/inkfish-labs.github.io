---
title: Collatz conjecture paths
nav_order: 7
---

# Follow the Collatz paths

Choose an integer. If it is even, divide it by two; if it is odd, multiply it
by three and add one. Repeat. The Collatz conjecture says that every positive
integer eventually reaches the same `4 → 2 → 1` cycle.

This example samples 2,500 starting values below one million, reverses each
sequence from the shared root, and turns each new edge according to whether
its value is even or odd. Frequently shared edges become stronger and darker,
revealing a dense tree of simple arithmetic rules.

![Thousands of Collatz paths branching away from the 4-2-1 cycle]({{ '/examples/collatz_conjecture.png' | relative_url }})

[Download the Python source]({{ '/examples/collatz_conjecture.py' | relative_url }}).

NumPy generates the reproducible sample and calculates the branch geometry.
Matplotlib draws the lightweight edge collection; OctoPy supplies the colour
map, theme, and final figure export.

{% capture example_source %}{% include_relative collatz_conjecture.py %}{% endcapture %}
<pre><code class="language-python">{{ example_source | escape }}</code></pre>
