import matplotlib.pyplot as plt
import numpy as np

from evolve import step_packet
from grid import make_grid
from wavepacket import make_wavepacket as gaussian_wavepacket

def plot_density_snapshots(
    L: float = 60.0,
    n_pts: int = 2048,
    m: float = 1.0,
    x0: float = 2.0,
    k0: float = 5.0,
    sigma: float = 1.5,
    alpha_values: tuple[float, ...] = (0.0, 0.002, 0.01),
    t_max: float = 1.5,
    dt: float = 0.01,
    snapshot_times: tuple[float, ...] = (0.0, 0.75, 1.5)
) -> None:
    x, dx = make_grid(L=L, n=n_pts)
    psi0 = gaussian_wavepacket(x, x0=x0, k0=k0, sigma=sigma, dx=dx)

    n_steps = int(round(t_max / dt))
    snap_indices = {
        min(range(n_steps + 1), key=lambda idx:abs(idx * dt - t_target)): t_target 
        for t_target in snapshot_times
    }

    fig, axes = plt.subplots(
        1, len(alpha_values), figsize=(5 * len(alpha_values), 4), sharey=True
    )
    if len(alpha_values) == 1:
        axes = [axes]

    for ax, alpha in zip(axes, alpha_values):
        psi = psi0.copy()

        if 0 in snap_indices:
            ax.plot(x, np.abs(psi) ** 2, label=f"t = {snap_indices[0]:.2f}")
        for step in range(1, n_steps + 1):
            psi = step_packet(psi, dx=dx, dt=dt, alpha=alpha, m=m)
            if step in snap_indices:
                ax.plot(
                    x,
                    np.abs(psi) ** 2,
                    label=f"t = {snap_indices[step]:.2f}",
                )
        ax.set_title(f"alpha = {alpha}")
        ax.set_xlabel("x")
        ax.grid(True, alpha=0.3)
        ax.legend()

    axes[0].set_ylabel("|psi(x, t)|^2")
    fig.suptitle("Spatial Density Snapshots")
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_density_snapshots()