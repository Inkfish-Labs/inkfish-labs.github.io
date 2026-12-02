"""Fit spring-force measurements and inspect the residuals."""

from octopy import Measurement, finish_plot, fit_data, scatter_with_residuals


def main() -> None:
    extension = [0.01, 0.02, 0.03, 0.04, 0.05, 0.06]
    force = Measurement.from_estimate(
        [0.24, 0.48, 0.73, 0.97, 1.22, 1.44], 0.04, unit="N"
    )

    fit = fit_data(extension, force)
    print(f"Spring constant: {fit.slope}")  # (24.17 ± 0.96) N m⁻¹
    print(f"Intercept: {fit.intercept}")  # (0.001 ± 0.037) N
    print(f"Reduced chi-squared: {fit.reduced_chi_squared:.2f}")  # 0.04

    fig = scatter_with_residuals(
        extension, force, title="Hooke's law", xlabel="Extension (m)",
        ylabel="Force (N)", show_stats=True
    )
    finish_plot(fig, filename="hookes_law.png", show=True)


if __name__ == "__main__":
    main()
