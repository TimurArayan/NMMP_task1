import numpy as np
from solver import explicit_transport_variable_a
from standart_values import X, Nx, T, U0, mu
from plot_utils import plot_b_parameter

# --- функция скорости ---
def a_xt(x, t):
    return np.sin(t / 4.5 - x / 2)

# --- исследуемые значения b ---
b_values = [1.0, 0.9, 0.5, 0.1] 
X_grid = np.linspace(0, X, Nx + 1)

# --- расчёты для разных b ---
solutions_dict = {}
U_ref = None  # эталонное решение при b=1

for b in b_values:
    times, solutions, _, _, _ = explicit_transport_variable_a(
        a=a_xt, X=X, Nx=Nx, T=T, U0=U0, mu=mu, against_flow=True, C=b
    )
    if abs(b - 1.0) < 1e-12:
        U_ref = solutions[-1]  # запоминаем эталонное решение
    else:
        solutions_dict[b] = solutions[-1]  # остальные решения

# --- построение графика ---
plot_b_parameter(
    X_grid,
    solutions_dict,
    U_ref,
    title=r"Влияние параметра $b$ на численное решение при $a = a(x,t)$",
)
