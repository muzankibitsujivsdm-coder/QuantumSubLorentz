import numpy as np

def measure_packet(psi, x, dx):
    dens = np.abs(psi) ** 2
    prob = np.sum(dens) * dx
    x_mean = np.sum(x * dens) * dx
    x2_mean = np.sum((x ** 2) * dens) * dx
    width = np.sqrt(max(0.0, x2_mean - x_mean ** 2))
    return prob, x_mean, width

if __name__ == "__main__":
    from grid import make_grid
    from wavepacket import make_wavepacket

    x, dx = make_grid(10.0, 512)
    psi = make_wavepacket(x, x0=-1.5, sigma=0.8, k0=2.0, dx=dx)
    prob, x_mean, width = measure_packet(psi, x, dx)
    print(f"prob={prob: .6f}, x_mean={x_mean:.4f}, width={width: .4f}")