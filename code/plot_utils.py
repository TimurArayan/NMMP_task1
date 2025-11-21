import matplotlib.pyplot as plt

def plot_comparison(times, solutions, X_grid, U_exact_all,
                    plot_times=(1, 5, 10, 15)):
    """
    Строит сравнение численного и точного решений в стиле Delphi-графика.
    Каждый момент времени выводится в отдельном окне нужного размера.
    """

    for t_target in plot_times:
        # Находим индекс ближайшего момента времени
        j = min(range(len(times)), key=lambda k: abs(times[k] - t_target))

        # Размер как у Delphi-графика: примерно 860x360 пикселей
        plt.figure(figsize=(8.6, 3.6), dpi=100)

        # Графики
        plt.plot(X_grid, solutions[j], 'b-', label='Численное решение', linewidth=1.4)
        plt.plot(X_grid, U_exact_all[j], 'r--', label='Точное решение', linewidth=1.2)

        # Оформление под Delphi
        plt.title(r'Решение уравнения переноса $U(x,t)$', fontsize=12, color='blue', pad=8)
        plt.xlabel(r'$x$', fontsize=11)
        plt.ylabel(r'$U(x,t)$', fontsize=11)

        plt.xlim(X_grid[0], X_grid[-1])
        plt.ylim(-0.1, 1.1)

        plt.legend(fontsize=10, loc='upper right', frameon=False)
        plt.grid(True, color='gray', linestyle='--', alpha=0.65, linewidth=0.5)

        # Убираем лишние поля
        plt.tight_layout(pad=0.6)

        # Сохраняем и показываем
        plt.savefig(f"python_t{t_target:.0f}.png", dpi=150, bbox_inches='tight', pad_inches=0.02)
        plt.show()





def plot_variable_speed(a_values, times, X_grid, solutions, plot_times=(1, 5, 10, 15)):
    """
    Строит два графика в стиле Delphi:
    1) Зависимость скорости a(x,t)
    2) Численное и точное решение U(x,t)
    для выбранных моментов времени t из plot_times.
    Принимает готовый массив a_values[t, x].
    """
    for t_target in plot_times:
        # Находим индекс ближайшего момента времени
        j = min(range(len(times)), key=lambda k: abs(times[k] - t_target))

        # === Создаём фигуру с двумя подграфиками (1 ряд, 2 столбца) ===
        fig, axs = plt.subplots(1, 2, figsize=(8.6, 3.6), dpi=100)

        # === (a) График скорости a(x,t) ===
        axs[0].plot(X_grid, a_values[j], 'r-', linewidth=1.6)
        axs[0].set_title(r"$\text{Скорость } a=a(x,t)$", fontsize=12, color='blue', pad=6)
        axs[0].set_xlabel(r"$x$", fontsize=11)
        axs[0].set_ylabel(r"$a(x,t)$", fontsize=11)
        axs[0].grid(True, color='gray', linestyle='--', alpha=0.65, linewidth=0.5)
        axs[0].set_xlim(X_grid[0], X_grid[-1])
        axs[0].set_ylim(-1, 1)

        # === (b) График решения U(x,t) ===
        axs[1].plot(X_grid, solutions[j], 'b-', linewidth=1.6, label='Численное решение')
        axs[1].set_title(r"$\text{Решение уравнения переноса } U=U(x,t)$", fontsize=12, color='blue', pad=6)
        axs[1].set_xlabel(r"$x$", fontsize=11)
        axs[1].set_ylabel(r"$U(x,t)$", fontsize=11)
        axs[1].grid(True, color='gray', linestyle='--', alpha=0.65, linewidth=0.5)
        axs[1].set_xlim(X_grid[0], X_grid[-1])
        axs[1].set_ylim(-0.1, 1.1)
        axs[1].legend(fontsize=9, loc='upper right', frameon=False)

        # === Компоновка и сохранение ===
        plt.tight_layout(pad=1.0)
        filename = f"python_t{int(t_target)}.png"
        plt.savefig(filename, dpi=150, bbox_inches='tight', pad_inches=0.02)
        plt.show()

    


def plot_b_parameter(X_grid, solutions_dict, U_exact_final, title=None, filename=None):
    plt.figure(figsize=(7, 4), dpi=130)

    for b, U_num in solutions_dict.items():
        plt.plot(X_grid, U_num, label=fr"$b={b:.2f}$", linewidth=1.5)

    plt.plot(X_grid, U_exact_final, 'k--', linewidth=1.8, label='b = 1')

    
    plt.xlabel(r"$x$")
    plt.ylabel(r"$U(x, T)$")
    plt.legend(fontsize=10)
    plt.grid(True, linestyle="--", alpha=0.6)
    plt.tight_layout()

    #if filename:
    #    plt.savefig(filename, dpi=200, bbox_inches="tight", pad_inches=0.02)
    # === Компоновка и сохранение ===
    filename = f"b_больше_1.png"
    plt.savefig(filename, dpi=150, bbox_inches='tight', pad_inches=0.02)
    plt.show()

    plt.show()
