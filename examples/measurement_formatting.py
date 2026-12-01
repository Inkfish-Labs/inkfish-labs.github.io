"""Demonstrate measurement factories, unit-aware formatting, and propagation."""

from octopy import Measurement


def main() -> None:
    pressure = Measurement.from_estimate(2_000_000, 100_000, unit="Pascals")
    print("Automatic:", pressure)
    print("Raw:", pressure.to_string(format="raw"))
    print("Scientific:", pressure.to_string(format="scientific"))

    print("Display in MPa:", pressure.to_string(unit="Pascals", prefix="mega"))
    print("Display in kPa:", pressure.to_string(unit="Pascals", prefix="kilo"))
    print("Stored value in Pascals:", pressure.value)

    doubled = pressure * 2
    print("Arithmetic result:", doubled.to_string(unit="Pa", prefix="mega"))

    times = Measurement.from_samples([1.2, 1.3, 1.4], unit="s")
    inverse_times = 1 / times
    print("Mean time:", times.to_string(uncertainty_digits=1))
    print("Mean inverse time:", inverse_times.to_string(format="scientific"))
    


if __name__ == "__main__":
    main()
