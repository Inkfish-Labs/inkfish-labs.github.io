---
title: Scientific constants
nav_title: Constants
nav_order: 10
---

# Scientific constants

Import constants through the `consts` module:

```python
from octopy import Measurement, consts

temperature = Measurement(300, 3, unit="K")
energy = consts.kb * temperature
print(energy.unit)  # joule
```

Each constant is a `float` subclass with `name`, `value`, `unit`, and `ref`
attributes. Constants carry `Unit` objects, so their dimensions and scales
participate in measurement arithmetic. Constants themselves have no uncertainty
and their uncertainties are not propagated.

## Available constants

| Name | Meaning | Value | Unit / reference |
| --- | --- | ---: | --- |
| `pi` | Pi | `3.141592653589793` | dimensionless / SI 2019 |
| `c` | Speed of light | `299792458` | m s⁻¹ / SI 2019 |
| `h` | Planck constant | `6.62607015e-34` | J s / SI 2019 |
| `hbar` | Reduced Planck constant | `h / (2 pi)` | J s / SI 2019 |
| `e` | Elementary charge | `1.602176634e-19` | C / SI 2019 |
| `kb` | Boltzmann constant | `1.380649e-23` | J K⁻¹ / SI 2019 |
| `Na` | Avogadro constant | `6.02214076e23` | mol⁻¹ / SI 2019 |
| `R` | Molar gas constant | `kb * Na` | J mol⁻¹ K⁻¹ / SI 2019 |
| `F` | Faraday constant | `e * Na` | C mol⁻¹ / SI 2019 |
| `sigma` | Stefan–Boltzmann constant | calculated from SI constants | W m⁻² K⁻⁴ / SI 2019 |
| `g` | Standard acceleration of gravity | `9.80665` | m s⁻² / CODATA 2018 |
| `G` | Newtonian constant of gravitation | `6.67430e-11` | m³ kg⁻¹ s⁻² / CODATA 2018 |
| `eps0` | Vacuum electric permittivity | `8.8541878128e-12` | F m⁻¹ / CODATA 2018 |
| `mu0` | Vacuum magnetic permeability | `1.25663706212e-6` | N A⁻² / CODATA 2018 |
| `me` | Electron mass | `9.1093837015e-31` | kg / CODATA 2018 |
| `mp` | Proton mass | `1.67262192369e-27` | kg / CODATA 2018 |
| `mn` | Neutron mass | `1.67492749804e-27` | kg / CODATA 2018 |
| `amu` | Atomic mass constant | `1.66053906660e-27` | kg / CODATA 2018 |
| `alpha` | Fine-structure constant | `7.2973525693e-3` | dimensionless / CODATA 2018 |
| `rydberg` | Rydberg constant | `10973731.568160` | m⁻¹ / CODATA 2018 |
| `bohr_radius` | Bohr radius | `5.29177210903e-11` | m / CODATA 2018 |
| `muB` | Bohr magneton | `9.2740100783e-24` | J T⁻¹ / CODATA 2018 |
| `ev` | Electron volt | `1.602176634e-19` | J / SI 2019 |
| `atm` | Standard atmosphere | `101325` | Pa / CODATA 2018 |
| `zero_celsius` | Celsius zero point | `273.15` | K / CODATA 2018 |

Values marked “calculated” are derived in the module from the listed
constants. The references and source values are defined in OctoPy's
`consts.py`. `pi` is accessible as `consts.pi` but is not included in the
module's printed list. To print the listed constants and their values, run
the source file from the OctoPy project root:

```powershell
python .\src\octopy\consts.py
```
