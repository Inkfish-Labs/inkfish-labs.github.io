"""Fit a simulated resonance peak and examine its residuals."""

import numpy as np

from octopy import Measurement, apply_theme, finish_plot, fit_model, lorentzian, scatter_with_residuals


def main() -> None:
    frequency = np.linspace(600, 1400, 41)
    rng = np.random.default_rng(42)
    response = Measurement(
        lorentzian(frequency, 2.4, 1000, 180, 0.15)
        + rng.normal(0, 0.06, frequency.size),
        0.06,
    )

    fit = fit_model(lorentzian, frequency, response, p0=[2.4, 1000, 180, 0.15])
    print(fit.summary())
    # amplitude = 2.396 ± 0.033
    # center = (1.0002 ± 0.0012) × 10³
    # width = 183.3 ± 5.2
    # ...
    
    print(f"Quality factor (center / width): {fit.values[1] / fit.values[2]:.2f}") # 5.46

    apply_theme()
    fig = scatter_with_residuals(
        frequency, response, model=lorentzian, p0=[2.4, 1000, 180, 0.15],
        title="A resonance in the noise", xlabel="Frequency (Hz)",
        ylabel="Response (a.u.)", label="Simulated measurements",
        color="C0", fit_color="C1", figsize=(9, 7),
    )
    finish_plot(fig, filename="resonance_fit.png", show=True)


if __name__ == "__main__":
    main()
