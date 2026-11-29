import numpy as np
from grid import make_grid
from wavepacket import make_wavepacket
from evolve import step_packet
from observable import measure_packet

def run_sim(L=10.0, n_pts=512, x0=-2.0, sigma=0.8, k0=2.5, dt=0.02, steps=150, alpha=0.0):
    x,dx = make_grid(L, n_pts)
    psi = make_wavepacket(x, x0=x0, sigma=sigma, k0=k0, dx=dx)

    history = []
    for step in range(steps + 1):
        t = step * dt
        prob, x_mean, width = measure_packet(psi, x, dx)
        history.append((t, prob, x_mean, width))
        if step < steps:
            psi = step_packet(psi, dx, dt=dt, alpha=alpha)

    return np.array(history)

if __name__ == "__main__":
    for a in [0.0, 0.01]:
        hist = run_sim(alpha=a)
        t_end, prob_end, x_end, w_end = hist[-1]
        t_end, prob_end, x_end, w_end = hist[-1]
        print(f"alpha={a: .3f} | t_end={t_end: .2f} | prob={prob_end: .6f} | x={x_end: .4f} | width={w_end: .4f}")