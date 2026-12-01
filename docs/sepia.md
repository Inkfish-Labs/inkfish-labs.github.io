---
title: Sepia flowcharts
nav_title: Sepia
nav_order: 90
description: Build and render flowcharts with the Inkfish Sepia Python API.
---

# Sepia flowcharts

[Sepia](https://github.com/Inkfish-Labs/Sepia_API) is a Python library for
building flowchart models and rendering them as SVG or transparent PNG images.
This reference covers Sepia {{ site.sepia_version }}.

Install the published package with:

```shell
python -m pip install Inkfish-Sepia
```

Sepia requires Python 3.9 or later and uses Pillow for PNG rendering. SVG export
does not require a browser or a separate diagram application.

## Quick start

```python
from sepia import Flowchart

chart = Flowchart(title="Order processing")
chart.add_block("start", "start", "Start")
chart.add_block("check", "decision", "In stock?")
chart.add_block("ship", "process", "Ship order")
chart.add_block("end", "end", "End")

chart.connect("start", "check")
chart.connect("check", "ship", "Yes")
chart.connect("check", "end", "No")
chart.connect("ship", "end")

chart.export("order-processing.svg")
chart.export("order-processing.png")
```

The `Flowchart` stores the model separately from its rendering. Add every block
before connecting it, and use the block IDs as the endpoints of each connection.

## Blocks and connections

### `Flowchart(title="")`

Creates an editable chart. `title` is optional and appears above the rendered
diagram. The chart exposes its `blocks`, `connections`, `colors`, and `title`
for inspection; the methods below validate changes and are preferred for
building or modifying a chart.

### `chart.add_block(id, kind, text)`

Adds one block and returns its `Block`. IDs must be unique, non-empty strings.
`kind` must be one of the supported block kinds, and `text` must be a non-empty
string. Text can contain newlines and Unicode characters.

```python
block = chart.add_block("record", "input_output", "Read sensor")
```

### `chart.connect(source, target, label="")`

Adds a directed connection between two existing block IDs and returns a
`Connection`. The optional label is text placed next to the route and is useful
for decision branches.

```python
chart.connect("record", "analyse")
chart.connect("analyse", "report", "Pass")
```

Sepia raises `ValueError` when IDs do not exist, IDs are duplicated, a block
kind is unknown, or a required value is missing.

## Block kinds

| Kind | Purpose |
| --- | --- |
| `start` | Beginning of a flow |
| `end` | End of a flow |
| `process` | Action or operation |
| `decision` | Branch, test, or yes/no question |
| `input_output` | Data entering or leaving the process |
| `document` | Document produced or used |
| `subprocess` | Reusable or separately defined process |
| `database` | Stored data |
| `preparation` | Initialization or setup |
| `connector` | Compact junction or join point |

`connector` blocks render at a smaller size and are useful where several
branches join before continuing.

## Colors

Every block kind has a two-color horizontal gradient. Replace the gradient for
one kind with `set_colors()`:

```python
chart.set_colors("process", "#d1ebfa", "#a9d8f6")
chart.set_colors("decision", "#fff0b8", "#ffd98a")
```

Both colors must be six-digit hexadecimal strings in `#RRGGBB` format. Sepia
normalizes valid colors to lowercase. `DEFAULT_COLORS` contains the package
defaults, and `KINDS` lists the supported kind names.

```python
from sepia import DEFAULT_COLORS, KINDS
```

## Rendering and export

### In memory

`render_svg()` returns an SVG document as a string:

```python
svg_text = chart.render_svg()
```

`render_png()` returns encoded PNG bytes, suitable for an HTTP response or
another in-memory consumer:

```python
png_bytes = chart.render_png()
```

`render_preview()` returns a Pillow `Image.Image`:

```python
image = chart.render_preview()
image.show()
```

### To a file

`export(path)` chooses the output format from the filename extension and
supports `.svg` and `.png`:

```python
chart.export("experiment-flow.svg")
chart.export("experiment-flow.png")
```

Both outputs preserve a transparent background. PNG output uses RGBA color,
while SVG output contains vector shapes and text.

For lower-level rendering access, construct `Renderer(chart)` and call its
`svg()` or `image()` methods:

```python
from sepia import Renderer

renderer = Renderer(chart)
svg_text = renderer.svg()
image = renderer.image()
```

## Save and reload

Save a chart as an editable JSON project with `save()` and reopen it with
`load()`:

```python
chart.save("order-processing.json")
restored = Flowchart.load("order-processing.json")
```

For dictionary-based storage, use the corresponding conversion methods:

```python
project = chart.to_dict()
restored = Flowchart.from_dict(project)
```

Project files include their blocks, connections, title, colors, and a format
version. Saving with no explicit title stores an empty title for compatibility
with older projects. Unsupported file versions and malformed projects raise
`ValueError`; invalid JSON remains a `JSONDecodeError`.

## Public model classes

The package also exports the dataclasses used by a chart:

```python
from sepia import Block, Connection

block = Block("start", "start", "Start")
connection = Connection("start", "finish", "Complete")
```

`Block` contains `id`, `kind`, and `text`. `Connection` contains `source`,
`target`, and an optional `label`. Constructing these objects directly does not
run the validation performed by `Flowchart.add_block()` and
`Flowchart.connect()`.

## Example: branching calculation

```python
from sepia import Flowchart

chart = Flowchart(title="Measurement workflow")
chart.add_block("start", "start", "Collect readings")
chart.add_block("check", "decision", "Enough samples?")
chart.add_block("more", "process", "Take more readings")
chart.add_block("save", "database", "Save measurements")
chart.add_block("analyse", "subprocess", "Calculate uncertainty")
chart.add_block("end", "end", "Report result")

chart.connect("start", "check")
chart.connect("check", "more", "No")
chart.connect("more", "check")
chart.connect("check", "save", "Yes")
chart.connect("save", "analyse")
chart.connect("analyse", "end")

chart.export("measurement-workflow.svg")
chart.save("measurement-workflow.json")
```

See the [Sepia API repository](https://github.com/Inkfish-Labs/Sepia_API) for
the source, tests, and release workflow.
