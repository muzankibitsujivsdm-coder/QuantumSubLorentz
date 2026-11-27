import numpy as np
def make_grid(L,n):
    x,dx = np.linspace(-L, L, num=n, endpoint=False, retstep=True)
    return x, dx

if __name__ == "__main__":
    x_vals,step=make_grid(10.0, 512)
    print("start:", x_vals[0])
    print("end:", x_vals[-1])
    print("dx:", step)