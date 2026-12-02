"""Compute sound speed from open-open tube resonance data in a CSV file."""

from pathlib import Path

from octopy import Measurement


def main() -> None:
    source = Path(__file__).with_name("speed_of_sound_data.csv")
    length = Measurement.from_csv(
        source, "length_m", uncertainty="length_error_m", unit="m"
    )
    frequency = Measurement.from_csv(
        source, "frequency_hz", uncertainty="frequency_error_hz", unit="Hz"
    )
    harmonic = Measurement.from_csv(source, "harmonic", unit="1")

    # Open-open tube, neglecting end corrections: f = n * c / (2 * L).
    speeds = 2 * length * frequency / harmonic
    mean_speed = speeds.mean()
    print("Individual speeds:", speeds.to_string(unit="m/s")) # ([340.000 344.000 336.000] ± [4.346 4.354 4.338]) m s⁻¹
    print("Mean speed:", mean_speed.to_string(unit="m/s")) # (340.000 ± 3.410) m s⁻¹


if __name__ == "__main__":
    main()
