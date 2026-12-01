# OctoPy documentation website

The documentation website for [OctoPy](https://inkfish-labs.github.io/):
a Python library for working with measurements, uncertainties, fitting, and
scientific plots.

The site includes:

- An API reference covering measurements, plotting, fitting, units, and more.
- Worked examples with downloadable Python source and sample figures.
- A searchable index of the reference and examples.
- A reference for [Sepia](https://github.com/Inkfish-Labs/Sepia_API), the Python
  flowchart model and SVG/PNG renderer.
- An introduction to [Inklets](https://github.com/inkfish-labs/inklets),
  the VS Code sidebar for inserting plotting calls and symbols.

The reference and example version is maintained in
[`_config.yml`](_config.yml). Check the notes on each page when using a
different version.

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

To run the example programs, install OctoPy with `pip install inkfish-octopy`.
Some examples have additional requirements; see the
[examples index](examples/index.md) for details.
