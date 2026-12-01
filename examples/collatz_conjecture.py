"""Draw many Collatz paths converging on the 4-2-1 cycle."""

from collections import defaultdict

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

from octopy import apply_theme, finish_plot, get_cmap


TURN_LEFT = np.deg2rad(8.45)
TURN_RIGHT = np.deg2rad(16.0)


def collatz_sequence(start: int) -> list[int]:
    """Return one Collatz sequence, stopping at 1."""
    sequence = [start]
    value = start
    while value != 1:
        value = value // 2 if value % 2 == 0 else 3 * value + 1
        sequence.append(value)
    return sequence


def build_tree(starts: np.ndarray) -> tuple[list, np.ndarray]:
    """Lay out the unique edges of all sequences as a turning-root tree."""
    edges: dict[tuple[int, int], tuple[tuple[float, float], tuple[float, float]]] = {}
    visits: defaultdict[tuple[int, int], int] = defaultdict(int)
    for start in starts:
        sequence = collatz_sequence(int(start))
        reverse_sequence = list(reversed(sequence))
        x = y = 0.0
        angle = np.deg2rad(-32.0)
        previous_position = (x, y)

        for parent, child in zip(reverse_sequence, reverse_sequence[1:]):
            angle += TURN_LEFT if child % 2 == 0 else -TURN_RIGHT
            x += np.cos(angle)
            y += np.sin(angle)
            position = (x, y)
            edge = (parent, child)
            edges[edge] = (previous_position, position)
            visits[edge] += 1
            previous_position = position

    segments = [positions for positions in edges.values()]
    colour_values = np.log1p([visits[edge] for edge in edges])
    return segments, colour_values


def draw_collatz_paths(sample_count: int = 5_000, seed: int = 27) -> plt.Figure:
    """Return a figure showing many sampled Collatz paths."""
    rng = np.random.default_rng(seed)
    starts = rng.integers(2, 1_000_001, size=sample_count)
    segments, visits = build_tree(starts)

    apply_theme(preset="presentation")
    fig, ax = plt.subplots(figsize=(12, 8), facecolor="#f7f9f4")
    ax.set_facecolor("#f7f9f4")

    background = LineCollection(
        segments,
        colors="#cbd9bf",
        linewidths=0.34,
        alpha=0.28,
    )
    ax.add_collection(background)

    normalised_visits = visits / visits.max()
    paths = LineCollection(
        segments,
        array=normalised_visits,
        cmap=get_cmap("flare"),
        linewidths=0.28 + normalised_visits * 2.2,
        alpha=0.48,
    )
    ax.add_collection(paths)
    ax.autoscale_view()
    ax.set_axis_off()
    ax.margins(0.025)

    ax.scatter([0], [0], s=18, color="#183e39", edgecolor="#f7f9f4", linewidth=1, zorder=4)
    ax.annotate(
        "1 → 4 → 2 → 1",
        xy=(0, 0),
        xytext=(13, -18),
        textcoords="offset points",
        color="#183e39",
        fontsize=9,
        fontfamily="monospace",
    )
    return fig


def main() -> None:
    fig = draw_collatz_paths(sample_count=5_000)
    finish_plot(fig, filename="collatz_conjecture.png", dpi=240, show=True)


if __name__ == "__main__":
    main()
