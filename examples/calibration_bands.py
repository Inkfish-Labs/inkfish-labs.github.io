"""Visualize confidence and prediction bands for a sensor calibration."""

import numpy as np

from octopy import Measurement, apply_theme, finish_plot, scatter_with_bands


def main() -> None:
    concentration = np.linspace(0, 10, 13)
    rng = np.random.default_rng(7)
    response = Measurement(
        0.4 + 0.72 * concentration + rng.normal(0, 0.3, concentration.size),
        0.3,
    )

    apply_theme()
    fig = scatter_with_bands(
        concentration, response, confidence_level=0.95,
        title="Calibrating a sensor", xlabel="Concentration (mg/L)",
        ylabel="Response (V)", label="Calibration samples",
        color="C0", fit_color="C1", figsize=(9, 5.5),
    )
    finish_plot(fig, filename="calibration_bands.png", show=True)


if __name__ == "__main__":
    main()
