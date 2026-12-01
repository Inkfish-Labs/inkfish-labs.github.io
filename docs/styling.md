---
title: Styling
nav_order: 8
---

# Styling and finalising figures

```python
from octopy import (
    apply_theme, quick_style, style_axis, show_plot, finish_plot, get_cmap, add_colorbar,
)
```

## `apply_theme(font_family="Noto Sans", *, preset="notebook")`

Apply a Seaborn/Matplotlib theme globally. Importing OctoPy and calling its
plotting functions do not apply a theme automatically. OctoPy bundles Noto
Sans; if the requested font is unavailable, Matplotlib's DejaVu Sans is used.

| Parameter | Meaning |
| --- | --- |
| `font_family` | Font family to use; defaults to the bundled `"Noto Sans"`. |
| `preset` | `"notebook"` (default), `"paper"`, or `"presentation"`. |

**Returns:** `None`. An unsupported preset raises `ValueError`.

```python
from octopy import apply_theme

apply_theme()  # changes global Matplotlib styling
apply_theme(preset="paper")
```

The presets adjust the grid, background, font sizes, and line widths:

| Preset | Best suited to |
| --- | --- |
| `notebook` | Interactive analysis; dark grid and light gray axes. |
| `paper` | Print-ready figures; white axes and finer lines. |
| `presentation` | Slides; larger labels and thicker lines. |

### Preset preview

All three presets style the same data, making the intended difference easy to
compare. Choose by where the figure will be read, not by personal preference
alone.

<div class="style-gallery">
  <figure>
    <img src="plotting_samples/theme_notebook.png" alt="Notebook style preset with a light grid and labels suited to interactive analysis">
    <figcaption><strong>notebook</strong><span>Default for exploration: balanced labels and a visible grid.</span></figcaption>
  </figure>
  <figure>
    <img src="plotting_samples/theme_paper.png" alt="Paper style preset with white axes and fine lines">
    <figcaption><strong>paper</strong><span>Print and export: restrained grid, white axes, and fine lines.</span></figcaption>
  </figure>
  <figure>
    <img src="plotting_samples/theme_presentation.png" alt="Presentation style preset with large labels and thick lines">
    <figcaption><strong>presentation</strong><span>Slides and projectors: larger type and heavier marks.</span></figcaption>
  </figure>
</div>

You can select a preset before creating the figure:

```python
from octopy import apply_theme, line_plot

apply_theme(preset="presentation")
fig = line_plot(time, signal, xlabel="Time (s)", ylabel="Signal (V)")
```

## `style_axis(ax, title=None, xlabel=None, ylabel=None)`

Set a title and/or axis labels on an existing Matplotlib axes.

| Parameter | Meaning |
| --- | --- |
| `ax` | Matplotlib `Axes` to style. |
| `title` | Optional title, styled bold at size 14; `None` leaves it unchanged. |
| `xlabel`, `ylabel` | Optional x and y labels; `None` leaves each unchanged. |

**Returns:** `None`.

```python
import matplotlib.pyplot as plt
from octopy import style_axis

fig, ax = plt.subplots()
style_axis(ax, title="Experiment", xlabel="Time (s)", ylabel="Distance (m)")
```

## `quick_style(ax, *, preset="paper", title=None, xlabel=None, ylabel=None, legend=True)`

Apply a theme and style an existing axes in one call. It can also add a legend
when the axes already has labeled artists.

| Parameter | Meaning |
| --- | --- |
| `ax` | Matplotlib `Axes` to style. |
| `preset` | Theme preset passed to `apply_theme`; defaults to `"paper"`. |
| `title`, `xlabel`, `ylabel` | Optional text; omitted labels remain unchanged. |
| `legend` | Add a legend if labeled artists exist; defaults to `True`. |

**Returns:** the same axes.

```python
from octopy import line_plot, quick_style

fig = line_plot([0, 1, 2], [1, 3, 5], label="measurements")
quick_style(fig.axes[0], title="Experiment", xlabel="Time (s)", ylabel="Distance (m)")
```

## `show_plot(fig=None)`

Show the supplied Matplotlib figure, or the current figure if omitted.
**Returns:** the displayed figure.

```python
from octopy import line_plot, show_plot

fig = line_plot([0, 1, 2], [1, 3, 5])
show_plot(fig)
```

## `finish_plot(fig, filename=None, save_directory=None, show=False, *, dpi=None)`

Apply `tight_layout()`, optionally save and/or show the figure, and return it.

| Parameter | Meaning |
| --- | --- |
| `fig` | Matplotlib `Figure` to finalize. |
| `filename` | Optional string or `Path` for the output file. No file is saved if `None`. |
| `save_directory` | Optional base directory; defaults to the current working directory. Created along with any needed parent directories when saving. |
| `show` | Show figures via `matplotlib.pyplot.show()` when `True`; defaults to `False`. |
| `dpi` | Optional resolution passed to `fig.savefig`; used only when saving. |

**Returns:** the same `Figure`. Saving and layout errors propagate to the
caller.

```python
from octopy import finish_plot, line_plot

fig = line_plot([0, 1, 2], [1, 3, 5])
finish_plot(fig)  # layout only; add filename="plot.png" to save
```

## Colormaps and colourbars

Colour-mapped plots such as [`scatter_plot`](plotting.html) default to Seaborn's
`"crest"`. Recommended maps:

| Map | Use for |
| --- | --- |
| `"crest"` (default, `DEFAULT_CMAP`) | Sequential data. |
| `"flare"` | Sequential data, warm tones. |
| `"Spectral"` (`DIVERGING_CMAP`) | Data centred on a meaningful midpoint, such as residuals. |

Any Seaborn or Matplotlib name works, including reversed forms such as
`"crest_r"`, as does a `Colormap` object.

### `get_cmap(cmap=None)`

Resolve a name or `Colormap` to a `Colormap` through
`seaborn.color_palette(..., as_cmap=True)`. `None` returns the default
(`"crest"`). Unknown names raise `ValueError`.

### `add_colorbar(fig, ax, mappable, label=None)`

Attach a colourbar for `mappable` (for example the return value of
`ax.scatter(..., c=...)`) to `ax`, optionally labelled, and return the
`Colorbar`. Call it before `finish_plot` so the layout leaves room for it.

```python
import matplotlib.pyplot as plt
from octopy import add_colorbar, finish_plot, get_cmap

fig, ax = plt.subplots()
points = ax.scatter([0, 1, 2], [1, 3, 5], c=[-1, 0, 1], cmap=get_cmap("Spectral"))
add_colorbar(fig, ax, points, label="Residual")
finish_plot(fig)
```
