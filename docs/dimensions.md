---
title: Dimensions and units
nav_title: Dimensions
nav_order: 5
---

# Dimensional analysis and units

```python
from octopy import Measurement, Unit
```

`Unit` stores seven SI base-dimension exponents in this order: metre (m),
second (s), kilogram (kg), ampere (A), kelvin (K), mole (mol), and candela
(cd). For example, metres per second have the vector
`(1, -1, 0, 0, 0, 0, 0)`. Multiplication adds exponents, division subtracts
them, and raising a unit to a power multiplies each exponent by that power.
For the underlying representation, compatibility rules, and Buckingham
$$4\Pi$$ theorem, see
[Dimensional analysis with seven-dimensional vectors](dimensional-analysis.html).

## Creating and combining units

```python
from octopy import Unit

metre = Unit("metre", "m", (1, 0, 0, 0, 0, 0, 0))
second = Unit("second", "s", (0, 1, 0, 0, 0, 0, 0))
speed = metre / second

print(speed.vector)  # (1.0, -1.0, 0.0, 0.0, 0.0, 0.0, 0.0)
print(speed)         # metre second^-1
Unit.set_display_style("symbol")
print(speed)         # ms^-1
print(speed.is_compatible(metre / second))  # True
```

`Unit` has `name`, `symbol`, `dimensions`, and positive `scale` attributes.
The `vector` property is an alias for `dimensions`; `is_dimensionless`
identifies dimensionless units. Compatibility compares dimensions, not scale,
so metres and centimetres are compatible. `Unit.convert(value, target)`
converts values between compatible units, and `Unit.base()` returns a
scale-one unit with the same dimensions.

## Parsing units

`Unit.parse()` recognises SI base and common derived units, spelling variants,
SI prefixes, and simple products, quotients, and powers. Supported operators
include `*`, `·`, `/`, `^`, and `**`; superscript 2 and 3 are also accepted.
For example:

```python
from octopy import Unit

centimetre = Unit.parse("cm")
speed = Unit.parse("cm/s")
area = Unit.parse("cm^2")

print(centimetre.scale)  # 0.01 relative to metres
print(centimetre.convert(100, "m"))  # 1.0
print(speed.dimensions)
print(area.scale)  # 0.0001 relative to square metres
```

Prefixes may be given by symbol or name, including the SI prefixes from quecto
through quetta. Parsing is case-sensitive where SI prefix symbols differ (for
example, `m` is milli and `M` is mega). Expressions with unsupported
operators or unrecognised units raise `ValueError`.

## Units in measurements

`Measurement` automatically parses recognised unit strings. It retains values
in the unit they were declared in; addition and subtraction convert the right
operand to the left operand's unit, while products, quotients, and powers
propagate dimensions and scale.

```python
from octopy import Measurement

length_cm = Measurement(100, 1, unit="cm")
length_m = Measurement(2, 0.05, unit="m")
total = length_cm + length_m

print(total.value)  # 300.0 (still expressed in centimetres)
print(total.unit)   # centimetre
```

When both operands have recognised units, addition and subtraction require
compatible dimensions. A missing unit is allowed and contributes no
dimensions. An unrecognised descriptive string, such as `"dB/decade"`, remains
display metadata and does not participate in dimensional arithmetic. See the
[measurement reference](measurement.html) for display units and prefixes.
