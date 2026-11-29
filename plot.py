import matplotlib.pyplot as plt
from simulate import run_sim

def plot_comparison(alphas=(0.0, 0.002, 0.01), L=20.0, n_pts=1024, steps=150, dt=0.01):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

    for a in alphas:
        hist = run_sim(L=L, n_pts=n_pts, dt=dt, steps=steps, alpha=a)
        t = hist[:, 0]
        x_mean = hist[:, 2]
        width = hist[:, 3]

        ax1.plot(t, x_mean, label=f"alpha={a}")
        ax2.plot(t, width, label=f"alpha={a}")

    ax1.set_title("Mean Position <x>(t)")
    ax1.set_xlabel("t")
    ax1.set_ylabel("<x>")
    ax1.legend()

    ax2.set_title("Packet Width (t)")
    ax2.set_xlabel("t")
    ax2.set_ylabel("width")
    ax2.legend()

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_comparison()