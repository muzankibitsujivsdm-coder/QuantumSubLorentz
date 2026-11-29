import numpy as np

def measure_packet(psi, x, dx):
    dens = np.abs(psi) ** 2
    prob = np.sum(dens) * dx
    x_mean = np.sum(x ** 2) * dx
    x2_mean = np.sum((x ** 2) * dens) * dx
    width = np.sqrt(max(0.0, x2_mean - x_mean ** 2))
    return prob, x_mean, width