"""Estimate gravitational acceleration using a linearised pendulum model."""

import numpy as np

from octopy import Measurement, apply_theme, finish_plot, fit_data, scatter_with_fit, symbols


def main() -> None:
    length = Measurement.from_estimate(
        [0.25, 0.40, 0.55, 0.70, 0.85, 1.00], 0.005, unit="m"
    )
    period = Measurement.from_estimate(
        [1.01, 1.27, 1.48, 1.68, 1.85, 2.01], 0.02, unit="s"
    )
    period_squared = period**2

    fit = fit_data(length, period_squared, model="york")
    gravity = 4 * np.pi**2 / fit.slope
    print(f"Estimated g: {gravity}") # (9.833 ± 0.245) m s⁻²
    print(f"Reduced {symbols['greek_chi']}{symbols['squared']}: {fit.reduced_chi_squared:.2f}") # 0.07
    print(f"P value: {fit.p_value:.3f}") #0.991

    apply_theme()
    fig = scatter_with_fit(
        length, period_squared, title="A simple pendulum",
        xlabel="Length (m)", ylabel="Period squared (s²)",
        show_stats=True
    )
    finish_plot(fig, filename="pendulum_gravity.png", show=True)


if __name__ == "__main__":
    main()
