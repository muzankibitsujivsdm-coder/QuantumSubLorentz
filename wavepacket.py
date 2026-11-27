import numpy as np
from grid import make_grid

def make_wavepacket(x, x0, sigma, k0, dx):
    env = np.exp(-((x - x0) ** 2) / (2* sigma ** 2))
    phase = np.exp(1j * k0 * x)
    psi = env * phase
    norm = np.sqrt(np.sum(np.abs(psi) ** 2) * dx)
    return psi / norm

if __name__ == "__main__":
    x, dx = make_grid(10.0, 512)
    psi = make_wavepacket(x, x0=0.0, sigma=1.0, k0=3.0, dx=dx)
    prob = np.sum(np.abs(psi) ** 2) *dx
    print("shape:", psi.shape)
    print("prob:", prob)