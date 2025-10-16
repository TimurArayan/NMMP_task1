from solver import explicit_transport_variable_a
from standart_values import X, Nx, T, C, U0, mu
import numpy as np
from plot_utils import plot_variable_speed


def a_xt(x, t):
    return np.sin(t / 4.5 - x / 2)


times, solutions, X_grid, h_t, lam = explicit_transport_variable_a(
    a_xt, X=X, Nx=Nx, T=T, U0=U0, mu=mu, against_flow=True, C=C
)


a_values = np.array([
    [a_xt(x, t) for x in X_grid] for t in times
])

plot_variable_speed(a_values, times, X_grid, solutions)