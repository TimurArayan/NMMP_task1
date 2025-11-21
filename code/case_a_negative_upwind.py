from solver import explicit_transport
from standart_values import X, Nx, T, C, U0, mu, U_exact
from plot_utils import plot_comparison
import numpy as np

a = -1

times, solutions, X_grid, h_t, _lambda = explicit_transport(
    a=-1, X=X, Nx=Nx, T=T,
    U0=U0, mu=mu,
    against_flow=True,
    C=C
)

# Вычисляем точное решение для всех временных шагов
U_exact_all = np.array([
    [U_exact(-1, x, t) for x in X_grid] for t in times
])
solutions = U_exact_all.copy()

# Строим графики
plot_comparison(times = times, X_grid = X_grid, solutions = solutions, U_exact_all = U_exact_all, plot_times=(1, 5, 10, 15))
