
"""
INKFISH LABS — CHAOS
A visualization of the Lorenz attractor.

A deterministic system with an unpredictable trajectory.
"""

import numpy as np
import matplotlib.pyplot as plt

from mpl_toolkits.mplot3d.art3d import Line3DCollection

from octopy import apply_theme, finish_plot, get_cmap, style_axis


# --------------------------------------------------
# 1. Simulate the Lorenz system
# --------------------------------------------------

def lorenz(state, sigma=10, rho=28, beta=8/3):
    x, y, z = state

    return np.array([
        sigma * (y - x),
        x * (rho - z) - y,
        x * y - beta * z,
    ])


def simulate(initial=(0.1, 0.0, 0.0), dt=0.005, steps=30000):
    trajectory = np.zeros((steps, 3))
    trajectory[0] = initial

    # Fourth-order Runge-Kutta integration
    for i in range(1, steps):
        p = trajectory[i - 1]

        k1 = lorenz(p)
        k2 = lorenz(p + dt * k1 / 2)
        k3 = lorenz(p + dt * k2 / 2)
        k4 = lorenz(p + dt * k3)

        trajectory[i] = p + dt * (
            k1 + 2*k2 + 2*k3 + k4
        ) / 6

    return trajectory


apply_theme(preset="presentation")

trajectory = simulate()

# Remove initial transient
trajectory = trajectory[2000:]

x, y, z = trajectory.T


# --------------------------------------------------
# 2. Visual identity
# --------------------------------------------------

BG = "#353535"
CYAN = "#42E8D5"
ORANGE = "#FFB36B"
WHITE = "#EAF2FF"
MUTED = "#71839E"
GRID = "#BEBEBE"

cmap = get_cmap("crest")

plt.rcParams.update({
    "figure.facecolor": BG,
    "axes.facecolor": BG,
    "text.color": WHITE,
})

fig = plt.figure(figsize=(14, 10), facecolor=BG)

ax = fig.add_subplot(
    111,
    projection="3d",
    facecolor=BG,
)

# --------------------------------------------------
# 3. Create the glowing trajectory
# --------------------------------------------------

points = trajectory.reshape(-1, 1, 3)

segments = np.concatenate(
    [points[:-1], points[1:]],
    axis=1,
)

normalised_time = np.linspace(0, 1, len(segments))

# Outer glow
glow = Line3DCollection(
    segments,
    cmap=cmap,
    linewidth=4.5,
    alpha=0.10,
)
glow.set_array(normalised_time)
ax.add_collection3d(glow)

# Main trajectory
line = Line3DCollection(
    segments,
    cmap=cmap,
    linewidth=0.95,
    alpha=0.95,
)
line.set_array(normalised_time)
ax.add_collection3d(line)

# --------------------------------------------------
# 4. Highlight the beginning and end
# --------------------------------------------------

ax.scatter(
    x[0], y[0], z[0],
    color=CYAN,
    s=45,
    edgecolors=WHITE,
    linewidths=0.8,
    depthshade=False,
)

ax.scatter(
    x[-1], y[-1], z[-1],
    color=ORANGE,
    s=65,
    edgecolors=WHITE,
    linewidths=1,
    depthshade=False,
)

# --------------------------------------------------
# 5. Camera and styling
# --------------------------------------------------

ax.set_xlim(-22, 22)
ax.set_ylim(-30, 30)
ax.set_zlim(0, 55)

ax.view_init(
    elev=25,
    azim=-55,
)

ax.set_box_aspect((1, 1.3, 0.85))

style_axis(ax, xlabel="X", ylabel="Y")
ax.set_zlabel("Z")

for axis_label in (ax.xaxis, ax.yaxis, ax.zaxis):
    axis_label.label.set_color(MUTED)

ax.tick_params(
    colors=MUTED,
    labelsize=7,
    length=0,
)

# Transparent dark panes
for axis in [ax.xaxis, ax.yaxis, ax.zaxis]:
    axis.pane.set_facecolor(BG)
    axis.pane.set_edgecolor(GRID)
    axis._axinfo["grid"]["color"] = GRID
    axis._axinfo["grid"]["linewidth"] = 0.5

# --------------------------------------------------
# 7. Export
# --------------------------------------------------

fig.subplots_adjust(
    left=0.02,
    right=0.98,
    top=0.82,
    bottom=0.19,
)

finish_plot(fig, filename="inkfish-chaos.png", dpi=240)
finish_plot(fig, filename="inkfish-chaos.svg", show=True)
