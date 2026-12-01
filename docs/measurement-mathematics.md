---
title: Measurement mathematics and assumptions
nav_title: Measurement maths
nav_order: 11
---

# Measurement mathematics and assumptions

This page explains the mathematics behind the
[`Measurement`](measurement.html). It is intended to help interpret
results, rather than describe the API. In the equations below, $$\sigma_x$$ is the
absolute **standard uncertainty** of an estimate $$x$$. Standard uncertainty
is the standard deviation of a probability distribution representing that
uncertainty; it is not automatically a confidence interval or instrument
accuracy specification.

For the theory behind unit compatibility and OctoPy's seven-dimensional
dimension vectors, see
[Dimensional analysis with seven-dimensional vectors](dimensional-analysis.html).

## First-order propagation

OctoPy propagates uncertainty by linearising a calculation around the supplied
values. For an output

$$
y = f(x_1, \ldots, x_n),
$$

the first-order, independent-input result is

$$
\sigma_y^2 = \sum_{i=1}^{n}
\left(\frac{\partial f}{\partial x_i}\right)^2 \sigma_{x_i}^2.
$$

The derivatives may be evaluated symbolically for a known operation or
numerically for `apply`. The numerical estimate is a central difference with
step size

$$
h_i = 10^{-6}\max(|x_i|, 1).
$$

This approximation is most useful when each uncertainty is small compared with
the scale over which the function bends. It does not represent asymmetric
distributions, nonlinear confidence limits, clipping, or discontinuities.

## Arithmetic formulas

Assuming $$x$$ and $$y$$ are independent:

| Operation                  | Output uncertainty |
| ---                        | --- |
| $$z=x+y$$ or $$z=x-y$$     | $$\sigma_z=\sqrt{\sigma_x^2+\sigma_y^2}$$ |
| $$z=xy$$                   | $$\sigma_z=\sqrt{(y \sigma_x)^2+(x \sigma_y)^2}$$ |
| $$z=x/y$$                  | $$\sigma_z=\vert z\vert \sqrt{(\sigma_x/x)^2+(\sigma_y/y)^2}$$ |
| $$z=x^a$$, with exact $a$  | $$\sigma_z=\vert a x^{a-1}\vert \sigma_x$$ |
| $$z=f(x)$$                 | $$\sigma_z=\vert f^{\prime}(x)\vert \sigma_x$$ |

The product and quotient formulas can also be written in terms of relative
uncertainties. For nonzero values,

$$
\left(\frac{\sigma_z}{z}\right)^2 =
\left(\frac{\sigma_x}{x}\right)^2 +
\left(\frac{\sigma_y}{y}\right)^2.
$$

For division by zero, a zero base at a singular derivative, or a function
outside its real domain, propagation is undefined and OctoPy rejects the
calculation or the uncertain input.

## Independence is an important assumption

The formulas above omit covariance. More generally,

$$
\sigma_y^2 =
\mathbf{g}^{\mathsf T}\mathbf{C}\mathbf{g},
$$

where $$\mathbf{g}$$ contains the partial derivatives and $$\mathbf{C}$$ is
the covariance matrix of the inputs. For two inputs,

$$
\sigma_{f(x,y)}^2 =
f_x^2\sigma_x^2 + f_y^2\sigma_y^2 +
2f_xf_y\,\operatorname{cov}(x,y).
$$

Treating inputs as independent means setting all off-diagonal covariance terms 
to zero. This is not valid merely because the values are entered separately.
Repeated use of one `Measurement`, a common calibration, a shared reference
standard, and simultaneous environmental drift can all create correlation.

For example, calculating $$x - x$$ is exactly zero in principle, whereas ordinary
independent-input propagation would report nonzero uncertainty. Avoid using
separate arithmetic operations as a substitute for a covariance-aware
analysis. A `Measurement` stores one value array and one uncertainty array, not
a covariance matrix or a graph of dependencies.

## Combining uncertainty components

`from_estimate` combines absolute, relative, and granularity components in
quadrature:

$$
 \sigma^2 = \sigma_{\mathrm{abs}}^2 +
(r|x|)^2 +
\sigma_{\mathrm{gran}}^2,
$$

where $$r$$ is the fractional relative uncertainty. This assumes that the
components are independent standard uncertainties. It does not combine
confidence intervals, manufacturer's quoted expanded uncertainties, or
maximum errors without first converting them to a compatible uncertainty
model.

The `granularity` argument is already a standard uncertainty. For example, if
a digital display is rounded to resolution $$q$$ and every value in one
rounding interval is equally plausible, a simple quantisation model gives

$$
\sigma_{\mathrm{round}} = \frac{q}{\sqrt{12}}.
$$

That conversion is an example, not a universal instrument rule. Use the
instrument's stated behaviour or an appropriate calibration model instead when
one is available.

## Summaries of repeated observations

For independent observations $$x_1,\ldots,x_n$$, the arithmetic mean is

$$
\bar{x}=\frac{1}{n}\sum_{i=1}^{n}x_i.
$$

`from_samples` estimates the sample standard deviation $$\sigma_s$$

$$
\sigma_s=\sqrt{\frac{1}{n-1}\sum_{i=1}^{n}(x_i-\bar{x})^2}
$$

and, in its default `"standard_error"` mode, reports

$$
\sigma_{\bar{x}}=\frac{\sigma_s}{\sqrt n}.
$$

The standard-deviation mode instead reports $$\sigma_s$$, which describes the spread
of individual observations rather than uncertainty in their mean. At least two
observations are required because $$s$$ uses $$n-1$$ degrees of freedom.

The standard-error interpretation assumes independent, representative
observations drawn under stable conditions. Drift, repeated use of the same
instrument, common calibration effects, or time correlation can invalidate it.
A fixed systematic effect is not reduced by taking more readings.

When `granularity` is supplied, `from_samples` combines it in quadrature with
the statistical spread $$\sigma_{\mathrm{spread}}$$:

When `granularity` is supplied, `from_samples` combines it in quadrature with
the statistical spread $$\sigma_{\mathrm{spread}}$$:

$$
\sigma_{\mathrm{reported}} =
\sqrt{\sigma_{\mathrm{spread}}^2+\sigma_{\mathrm{gran}}^2}.
$$

## Meaning of `Measurement.mean()`

For values already stored as a `Measurement`, `mean()` uses two contributions.
If the individual absolute uncertainties are $$\sigma_i$$, their independent
propagation through the arithmetic mean contributes

$$
\sigma_{\mathrm{propagated}} =
\frac{\sqrt{\sum_{i=1}^{n}\sigma_i^2}}{n}.
$$

The result also includes the observed sample scatter:

$$
\sigma_{\bar{x}} =
\sqrt{\left(\frac{\sigma_s}{\sqrt n}\right)^2 +
\sigma_{\mathrm{propagated}}^2}.
$$

This formula treats the scatter estimate and the supplied per-reading
uncertainties as independent. They may instead describe overlapping sources
of noise. In that case, adding them can double-count the same variation.
Shared systematic uncertainty is not reduced as $$1/\sqrt n$$ and is not
represented by this formula.

Use `from_samples` when the observations do not already have separate
individual uncertainty estimates. Use a purpose-built uncertainty budget or
covariance model when the experiment has correlated, hierarchical, or
systematic components.

## Exact values, unknown uncertainty, and zero uncertainty

If a `Measurement` has no uncertainty, OctoPy propagates `None`; it does
**not** infer that the value is exact. A supplied uncertainty of zero does
describe an exactly known quantity under the current model, but this often
overstates knowledge about real experimental data.

When uncertainty is absent, be careful not to compare `None` with zero. They
have different meanings:

| Representation | Meaning in OctoPy |
| --- | --- |
| `None` | Uncertainty has not been supplied or estimated |
| `0` | Uncertainty is declared to be zero |

## Broadcast arrays

Array operands follow NumPy broadcasting. Propagation is elementwise:
each output element uses the value and uncertainty of the corresponding
broadcast input elements. Broadcasting changes how arrays align; it does not
introduce or track correlation between elements.

For axes of repeated observations, select the axis explicitly when the
experiments represented by an array should be kept separate.

## Reporting and limitations

Propagated values and standard uncertainties are computed first; formatting
does not change them. Rounding a value and uncertainty for display should
therefore be considered the final presentation step, not an analysis step.

The `Measurement` model is appropriate for uncomplicated uncertainty
propagation with independent inputs and smooth functions. It is not a
replacement for:

- full covariance or Bayesian inference;
- nonlinear uncertainty propagation by Monte Carlo simulation;
- confidence intervals for small or non-normal samples;
- interval, maximum-error, or tolerance analysis;
- calibration models with shared systematic terms;
- uncertainties in the independent variable of a regression; or
- treatment of discrete, bounded, or strongly asymmetric distributions.

For fitting limitations, including the treatment of x uncertainty and error
correlation, see the [fitting reference](fitting.html).
