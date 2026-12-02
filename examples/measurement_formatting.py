"""Demonstrate measurement factories, unit-aware formatting, and propagation."""

from octopy import Measurement


def main() -> None:
    pressure = Measurement.from_estimate(2_000_000, 100_000, unit="Pascals")
    print("Automatic:", pressure) # (2.000 x 10⁶ ± 1.000 x 10⁵) Pa
    print("Raw:", pressure.to_string(format="raw")) # (2000000 ± 100000) Pa
    print("Scientific:", pressure.to_string(format="scientific")) # (2.000 x 10⁶ ± 1.000 x 10⁵) Pa

    print("Display in MPa:", pressure.to_string(unit="Pascals", prefix="mega")) # (2.000 ± 0.100) MPa
    print("Display in kPa:", pressure.to_string(unit="Pascals", prefix="kilo")) # (2.000 x 10³ ± 100.000) kPa
    print("Stored value in Pascals:", pressure.value) # 2000000.0

    doubled = pressure * 2
    print("Arithmetic result:", doubled.to_string(unit="Pa", prefix="mega")) # (4.000 ± 0.200) MPa

    times = Measurement.from_samples([1.2, 1.3, 1.4], unit="s")
    inverse_times = 1 / times
    print("Mean time:", times.to_string(uncertainty_digits=1)) # (1.30 ± 0.06) s
    print("Mean inverse time:", inverse_times.to_string(format="scientific")) # (7.692 x 10⁻¹ ± 3.846 x 10⁻²) Hz
    print("Inverse time units:", inverse_times.unit) # hertz
    


if __name__ == "__main__":
    main()
