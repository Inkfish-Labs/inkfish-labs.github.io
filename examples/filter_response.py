"""Plot and analyse the simulated response of a first-order low-pass filter."""

import numpy as np

from octopy import (
    Measurement, apply_theme, bode_plot, cutoff_frequency, finish_plot,
    gain_to_db, rolloff_slope,
)


def main() -> None:
    frequency = np.logspace(1, 5, 50)
    cutoff = 1000.0
    gain = Measurement(1 / np.sqrt(1 + (frequency / cutoff) ** 2), 0.002)
    phase = Measurement(-np.degrees(np.arctan(frequency / cutoff)), 1.0)
    gain_db = gain_to_db(gain)
    measured_cutoff = cutoff_frequency(frequency, gain_db.value, reference_db=0)
    slope = rolloff_slope(frequency, gain_db.value, 10_000, 100_000)
    print(f"Cutoff frequency: {measured_cutoff:.0f} Hz") # 995 Hz
    print(f"High-frequency roll-off: {slope}") # (-19.967 ± 0.006) dB/decade

    apply_theme()
    fig = bode_plot(
        frequency, gain, phase, title="First-order low-pass filter",
        label="Simulated response", color="C0", phase_color="C1",
        figsize=(9, 5.5),
    )
    fig.axes[0].axvline(
        measured_cutoff, color="C2", linestyle="--", label="Half-power cutoff"
    )
    fig.axes[0].legend()
    finish_plot(fig, filename="filter_response.png", show=True)


if __name__ == "__main__":
    main()
