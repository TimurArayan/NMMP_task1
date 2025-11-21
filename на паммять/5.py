import numpy as np
import matplotlib.pyplot as plt

### Свободные данные
t0 = 0
Nx = 200
C = 1  # коэффициент CFL
X = 10

### Табличные данные
def U0(x):
    return 0.0

def mu(t):
    return np.exp(-t / 20) * np.abs(np.sin(t))

def a_xt(x, t):
    return np.sin(t/4.5 - x/2)

### Расчет параметров
h_x = X / Nx
X_grid = np.linspace(0, X, Nx+1)

### Настройка графиков
plt.ion()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

### Метод
t = t0
U = np.array([U0(x) for x in X_grid])

while True:
    # шаг по времени по max|a|
    a_vals = np.array([abs(a_xt(x, t)) for x in X_grid])
    amax = np.max(a_vals)
    h_t = C * h_x / amax if amax != 0 else C * h_x
    t_new = t + h_t

    # локальный CFL
    CFL = amax * h_t / h_x
    if CFL <= 1:
        courant_text = "Условие Куранта выполняется"
    else:
        courant_text = "Условие Куранта не выполняется"

    # Численное решение
    U_new = np.zeros(Nx+1)
    U_new[0] = mu(t_new)  # граничное условие слева

    for i in range(1, Nx):
        a_loc = a_xt(X_grid[i], t)
        lam = a_loc * h_t / h_x
        if lam >= 0:
            U_new[i] = (1 - lam) * U[i] + lam * U[i-1]
        else:
            U_new[i] = (1 + lam) * U[i] - lam * U[i+1]

    U_new[Nx] = U[Nx]  # правая граница
    U = U_new
    t = t_new

    # === Левый график: решение ===
    ax1.clear()
    ax1.plot(X_grid, U, color="blue", label="Численное решение")
    ax1.plot([], [], color="none", label=f"CFL = {CFL:.2f}\n{courant_text}")
    ax1.legend(loc="upper right")
    ax1.set_ylim(0, 1)
    ax1.set_xlim(0, X)
    ax1.set_title(f"t = {t:.2f}")

    # === Правый график: профиль скорости ===
    ax2.clear()
    a_profile = [a_xt(x, t) for x in X_grid]
    ax2.plot(X_grid, a_profile, 'r')
    ax2.set_title("Скорость a(x,t)")
    ax2.set_xlabel("x")
    ax2.set_ylabel("a(x,t)")
    ax2.set_ylim(-1.1, 1.1)
    ax2.grid(True)

    plt.pause(h_t)
