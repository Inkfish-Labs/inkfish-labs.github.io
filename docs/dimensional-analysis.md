---
title: Dimensional analysis with seven-dimensional vectors
nav_title: Dimensional analysis
nav_order: 12
---

# Dimensional analysis with seven-dimensional vectors

Dimensional analysis treats a physical quantity's units as a collection of
base-dimension exponents. Choosing the seven SI base dimensions gives a
fixed-coordinate representation for every supported unit:

$$
[Q]=(e_L,e_T,e_M,e_I,e_\Theta,e_N,e_J).
$$

The seven entries are respectively the exponents of length, time, mass,
electric current, thermodynamic temperature, amount of substance, and
luminous intensity. OctoPy therefore uses the fixed SI order
$(m,s,kg,A,K,mol,cd)$. These are not seven spatial directions; they are
coordinates in an abstract basis chosen to describe dimensions.

For example, acceleration has dimensions

$$
[a] = (1,-2,0,0,0,0,0),
$$

because $$a$$ is expressed in $\mathrm{m\,s^{-2}}$.

## Why vectors work

Multiplying quantities multiplies their units, and exponents add when powers
with the same base are multiplied. Therefore dimensional representation turns
unit multiplication into vector addition:

$$
[Q_1Q_2]=[Q_1]+[Q_2],
\qquad
[Q_1/Q_2]=[Q_1]-[Q_2],
\qquad
[Q^p]=p[Q].
$$

Consequently, the vector for mass is $$(0,0,1,0,0,0,0)$$. Combining it with
the acceleration vector gives force:

$$
[F]=[m]+[a]
=(0,0,1,0,0,0,0)+(1,-2,0,0,0,0,0)
=(1,-2,1,0,0,0,0).
$$

Energy is force times length:

$$
[E]=[F]+[L]=(2,-2,1,0,0,0,0).
$$

This additive structure is why a seven-element vector can be checked and
combined efficiently.

## Dimensional homogeneity

Only dimensionally compatible quantities can be added or subtracted. If

$$
A+B=C,
$$

is physically meaningful, every term must have the same dimension vector:

$$
[A]=[B]=[C].
$$

Equality of vectors is also a test for unit compatibility. Metres and
centimetres both have vector $$(1,0,0,0,0,0,0)$$, although their numerical
scale differs. A dimension vector records the kind of quantity, not the size
of its unit.

A dimensionless quantity has the zero vector:

$$
\mathbf{0}=(0,0,0,0,0,0,0).
$$

Ratios of compatible quantities are therefore dimensionless. Plane angles and
the arguments of functions such as $$\sin$$, $$\exp$$, and $$\log$$ are also
required to be dimensionless under standard physical notation.

## Dimension vectors do not complete an equation

The rule $$[F]=[ma]$$ identifies compatible dimensions, but it cannot prove
that a numerical coefficient is $$1$$ rather than $$2$$, $$\pi$$, or some
measured constant. Dimensional analysis also does not predict the form of an
arbitrary dimensionless function.

For example, a mechanically possible relation among $$n$$ quantities can often
be reduced to dimensionless groups. If their dimension vectors form a matrix
of rank $$r$$, the Buckingham $$\Pi$$ theorem produces $$n-r$$ independent
dimensionless groups. The physical law must then be a relation among those
groups; experiments or additional theory determine its precise form.

Dimensional analysis is therefore a consistency check and an organising
tool, not a substitute for a physical model.

## In OctoPy

`Unit` applies the vector rules described above: multiplication adds vectors,
division subtracts them, and powers scale every component. Unit scale is
stored separately, so compatibility and conversion remain distinct
operations.

See [Dimensions and units](dimensions.html) for the `Unit` API and
[Measurement mathematics and assumptions](measurement-mathematics.html) for
the related treatment of values and uncertainty. Uncertainty propagation does
not remove dimensional requirements: a value and its absolute uncertainty
must have the same dimensions.
