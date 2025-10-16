# perturbation_experiment.py
import os
import numpy as np
import matplotlib.pyplot as plt

# === ПАРАМЕТРЫ (можешь менять) ===
X = 10.0
Nx = 400
T = 5.0            # время моделирования (подбери, чтобы увидеть эффект)
a = 1.0
C = 0.9            # b (CFL coefficient)
omega = 2.0        # частота синус-возмущения
A_values = [0.0, 0.025, 0.05, 0.075, 0.1]

# === Функции начального/граничного условий ===
def U0_base(x):
    # ненаулевое начальное условие (гаусс), чтобы возмущение давало эффект
    return np.exp(-((x - 3.0) ** 2))

def mu(t):
    # можно оставить ноль или свое mu(t); для эксперимента можно 0
    return 0.0

# === Сетка и параметры ===
h_x = X / Nx
X_grid = np.linspace(0.0, X, Nx + 1)
h_t = C * h_x / abs(a)
lam = a * h_t / h_x

# === Решатель (явная схема против потока, a>0 вариант) ===
def solve_explicit(U_init):
    U = U_init.copy()
    t = 0.0
    # шаги до T
    while t < T - 1e-12:
        t_new = t + h_t
        U_new = np.zeros_like(U)
        # граничное условие слева (для a>0)
        U_new[0] = mu(t_new)
        # обновление по схеме "уголок"
        for i in range(1, Nx + 1):
            U_new[i] = (1 - lam) * U[i] + lam * U[i - 1]
        U = U_new
        t = t_new
    return U

# === Базовое решение (без возмущения) ===
U0_init = np.array([U0_base(x) for x in X_grid])
U_base = solve_explicit(U0_init)

# === Эксперименты по A ===
results = []
eps1_list = []
eps2_list = []
delta_list = []

for A in A_values:
    # возмущённое начальное условие
    delta_x = A * np.sin(omega * X_grid)
    U0_pert_init = U0_init + delta_x
    U_pert = solve_explicit(U0_pert_init)

    diff = U_pert - U_base
    eps1 = np.sqrt(np.mean(diff ** 2))        # L2 (усреднённая)
    eps2 = np.max(np.abs(diff))               # L_inf
    delta_max = np.max(np.abs(delta_x))       # = |A|

    results.append((A, delta_max, eps1, eps2))
    eps1_list.append(eps1)
    eps2_list.append(eps2)
    delta_list.append(delta_max)

# === Печать таблицы в консоль (чисто, без LaTeX) ===
print(f"{'A':>7} {'delta_max':>12} {'eps1 (L2)':>14} {'eps2 (Linf)':>14}")
for A, dmax, e1, e2 in results:
    print(f"{A:7.3f} {dmax:12.6e} {e1:14.6e} {e2:14.6e}")

# === Построение и сохранение графиков ===
out_dir = "images"
os.makedirs(out_dir, exist_ok=True)

# 1) eps vs A
plt.figure(figsize=(7,4))
plt.plot(A_values, eps1_list, marker='o', linestyle='-', label=r'$\varepsilon_1$ (L2)')
plt.plot(A_values, eps2_list, marker='s', linestyle='--', label=r'$\varepsilon_2$ (L_\infty)')
plt.xlabel(r'$A$ (амплитуда возмущения)')
plt.ylabel('Ошибка')

plt.grid(True)
plt.legend()
plt.tight_layout()
path1 = os.path.join(out_dir, "errors_vs_A.png")
plt.savefig(path1, dpi=150, bbox_inches='tight')
plt.show()

# 2) eps vs delta_max (технически delta_max == A, но сохраняем второй график)
plt.figure(figsize=(7,4))
plt.plot(delta_list, eps1_list, marker='o', linestyle='-', label=r'$\varepsilon_1$ (L2)')
plt.plot(delta_list, eps2_list, marker='s', linestyle='--', label=r'$\varepsilon_2$ (L_\infty)')
plt.xlabel(r'$\delta_{\max}$')
plt.ylabel('Ошибка')
plt.title('Зависимость ошибок от максимального возмущения $\delta_{max}$')
plt.grid(True)
plt.legend()
plt.tight_layout()
path2 = os.path.join(out_dir, "errors_vs_delta.png")
plt.savefig(path2, dpi=150, bbox_inches='tight')
plt.show()

print(f"\nГрафики сохранены: {path1}, {path2}")
