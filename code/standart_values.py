import numpy as np

X = 10
Nx = 400
T = 15

C = 1.0


def U0(x):
    return (x/X)**2 * np.abs(np.cos(x-1))

def mu(t):
    return (1 - np.exp(-t/10)) * np.abs(np.cos(t)) 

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
