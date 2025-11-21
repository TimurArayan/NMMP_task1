import numpy as np
import matplotlib.pyplot as plt

### Свободные данные
t0 = 0
Nx = int(input("Nx = "))
a = float(input("a = "))
C = float(input("h_t = C * h_x / |a|, C = "))
T = int(input("T = "))

### Проверка Курганата
if C <= 1:
    courant_text = "Условие Куранта выполняется"
else:
    courant_text = "Условие Куранта не выполняется"


### Табличные данные
X = 10

def U0(x):
    return 0.0

def mu(t):
    return np.exp(-t / 20) * np.abs(np.sin(t))

def U_solution(x, t):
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


### Расчет параметров
h_x = X / Nx
X_grid = np.linspace(0, X, Nx+1)
h_t = C * h_x / abs(a)
_lambda = a * h_t / h_x


### Настройка графиков
plt.ion()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))

### Массивы для построение графика № 2
time_vals = []
error_vals = []


### Метод
# Задание начальных значений
t = t0
U = np.array([U0(x) for x in X_grid])

# Цикл
while t <= T:
    # Обновление параметров
    t_new = t + h_t
    U_new = np.zeros(Nx+1)
    if a > 0:
        U_new[0] = mu(t_new)
        for i in range(1, Nx+1):
            U_new[i] = U[i] * (1 - _lambda) + _lambda * U[i-1]
    elif a < 0:
        U_new[Nx] = mu(t_new)
        for i in range(Nx-1, -1, -1):
            U_new[i] = U[i] * (1 + _lambda) - _lambda * U[i+1]
    U = U_new
    t = t_new

    # Точное решение
    U_exact = np.array([U_solution(x, t) for x in X_grid])

    # График решений
    ax1.clear()
    ax1.plot(X_grid, U, color="blue", label="Численное решение")
    ax1.plot(X_grid, U_exact, color="red", linestyle="--", label="Точное решение")
    ax1.plot([], [], color="none", label=f"a = {a}\nC = {C}\n{courant_text}")
    ax1.legend(loc="upper right")
    ax1.set_ylim(0, 1)
    ax1.set_xlim(0, X)
    ax1.set_title(f"t = {t:.2f}")

    # Вычисление ошибки
    error = np.sqrt(np.mean((U - U_exact)**2))
    time_vals.append(t)
    error_vals.append(error)

    # График ошибки
    ax2.clear()
    ax2.plot(time_vals, error_vals, color="purple")
    ax2.set_title(f"Ошибка {error_vals[-1]:.1g}, макссимальная {max(error_vals):.1g}")
    ax2.set_xlabel("t")
    ax2.set_ylabel("Ошибка L2")
    ax2.grid(True)

    #
    plt.pause(h_t)
