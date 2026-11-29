import numpy as np
from grid import make_grid
from wavepacket import make_wavepacket
from dispersion import omega_deformed

def step(psi, dx, dt, alpha=0.0, m=1.0):
    n = psi.size
    k = 2.0 * np.pi * np.fft.fftfreq(n, d=dx)
    w = omega_deformed(k, alpha=alpha, m=m)
    psi_k = np.fft.fft(psi)
    psi_k = psi_k *np.exp(-1j * w * dt)
    return np.fft.ifft(psi_k)

if __name__ == "__main__":
    x,dx = make_grid(10.0, 512)
    psi = make_wavepacket(x, x0=2.0, sigma=1.0, k0=3.0, dx=dx)

    dt = 0.005
    steps = 100
    alpha = 0.01

    initial_prob = np.sum(np.abs(psi) ** 2) * dx
    for _ in range(steps) :
        psi = step(psi, dx, dt, alpha=alpha, m=1.0)
    final_prob = np.sum(np.abs(psi) ** 2) *dx

    print("Initial Probability:", initial_prob)
    print("Final Probability:", final_prob)
