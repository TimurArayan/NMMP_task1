import numpy as np

X = 10
Nx = 400
T = 15
a = -1
C = 1.0


def U0(x):
    return 0.0

def mu(t):
    return np.exp(-t / 20) * np.abs(np.sin(t))

# Точное решение
def U_exact(a, x, t):
    if a > 0:
        if x >= a * t:
            return U0(x - a * t)
        else:
            return mu(t - x / a)
    elif a < 0:
        if X - x >= np.abs(a) * t:
            return U0(X - x - np.abs(a) * t)
        else:
            return mu(t - (X - x) / np.abs(a))
