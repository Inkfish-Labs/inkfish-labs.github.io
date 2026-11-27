# LabPlotLib documentation website

The documentation website for [LabPlotLib](https://labplotlib.github.io/):
a Python library for working with measurements, uncertainties, fitting, and
scientific plots.

The site includes:

- An API reference covering measurements, plotting, fitting, units, and more.
- Worked examples with downloadable Python source and sample figures.
- A searchable index of the reference and examples.
- An introduction to [LabPlotLib-snippets](https://github.com/LabPlotLib/LabPlotLib-snippets),
  the VS Code sidebar for inserting plotting calls and symbols.

The reference describes LabPlotLib 0.8.0, while the examples were tested with
0.6.0. Check the notes on each page when using a different version.

## Repository layout

- [`index.html`](index.html): home page.
- [`docs/`](docs/): API reference pages and plotting samples.
- [`examples/`](examples/): worked examples, Python files, and figures.
- [`_layouts/`](_layouts/): shared page layout.
- [`assets/`](assets/): site styles and search behavior.
- [`search-index.json`](search-index.json): Jekyll-generated search index.
- [`_config.yml`](_config.yml): Jekyll site configuration.

## Preview locally

The site uses Jekyll and Liquid, so opening the source HTML directly will not
render the site or its search index. With Ruby and Jekyll installed, run:

```shell
jekyll serve
```

Open the local address printed by Jekyll. On Windows, Jekyll's recommended
approach is to use [Windows Subsystem for Linux](https://jekyllrb.com/docs/installation/windows/).
GitHub Pages builds the site with Jekyll; the
[GitHub Pages local testing guide](https://docs.github.com/en/pages/setting-up-a-github-pages-site-with-jekyll/testing-your-github-pages-site-locally-with-jekyll)
describes how to use its dependency versions locally.

## Updating content

Reference and example pages use Markdown with Jekyll front matter and the shared
layout. The search index is generated from those pages during the site build.
When adding a page, give it a title in the front matter and link to it from the
relevant index or home page. Example pages may also include a downloadable
Python file and a generated figure.

To run the example programs, install LabPlotLib with `pip install labplotlib`.
Some examples have additional requirements; see the
[examples index](examples/index.md) for details.
