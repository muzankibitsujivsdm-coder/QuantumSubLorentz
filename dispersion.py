import numpy as np

def omega_deformed(k, alpha=0.0, m=1.0):
    base = 0.5 * (k ** 2) / m
    deform = alpha * (k ** 4)
    return base + deform

if __name__ == "__main__":
    k_test = np.linspace(-5.0, 5.0, 5)
    w_vals = omega_deformed(k_test, alpha=0.01)
    print("k:", k_test)
    print("omega:", w_vals)