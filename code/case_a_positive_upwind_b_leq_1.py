import numpy as np
from solver import explicit_transport
from standart_values import X, Nx, T, U0, mu, U_exact
from plot_utils import plot_b_parameter

# === Исходные данные ===
a = 1.0                 # постоянная скорость
b_values = [1.0, 0.9, 0.5, 0.1]    # исследуемые значения b
X_grid = np.linspace(0, X, Nx + 1)

# === Точное решение при t = T ===
U_exact_final = np.array([U_exact(a, x, T) for x in X_grid])

# === Расчёт численных решений для разных b ===
solutions_dict = {}

for b in b_values:
    times, solutions, _, _, _ = explicit_transport(
        a=a, X=X, Nx=Nx, T=T, U0=U0, mu=mu, against_flow=True, C=b
    )
    solutions_dict[b] = solutions[-1]

# === Построение графика ===
plot_b_parameter(
    X_grid,
    solutions_dict,
    U_exact_final,
    title=r"Влияние параметра $b$ на численное решение ($a>0$)",
    filename="images/scheme_apos_b_compare.png"
)
