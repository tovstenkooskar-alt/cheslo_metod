from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def picture(filename):
    folder = Path(__file__).resolve().parent / "img"
    folder.mkdir(exist_ok=True)
    return folder / filename


def jacobi(A, b, x0=None, eps=1e-10, max_iter=1000, verbose=False):
    """
    Метод Якоби для решения Ax = b.

    Возвращает: (x, journal, status)
      x       - найденное приближение
      journal - список записей {iter, residual, step}
      status  - 'ok' | 'max_iter' | 'diverged'
    """
    A = np.asarray(A, dtype=float)
    b = np.asarray(b, dtype=float)
    n = len(b)

    if x0 is None:
        x = np.zeros(n)
    else:
        x = np.array(x0, dtype=float)

    diag = np.diag(A)
    if np.any(np.abs(diag) < 1e-15):
        raise ValueError("На диагонали есть нули — метод Якоби неприменим")

    journal = []
    prev_residual = None

    for k in range(1, max_iter + 1):
        # — Итерация Якоби —————————————————————————————————————
        x_new = (b - A @ x + diag * x) / diag

        # — Контрольные величины ———————————————————————————————
        residual = np.linalg.norm(A @ x_new - b)
        step = np.linalg.norm(x_new - x)

        journal.append({
            "iter": k,
            "residual": residual,
            "step": step,
        })

        if verbose:
            print(
                f"iter {k:3d}: residual = {residual:.3e}, "
                f"step = {step:.3e}"
            )

        # — Проверка расходимости ———————————————————————————————
        if prev_residual is not None and residual > 1e6 * prev_residual:
            return x_new, journal, "diverged"
        prev_residual = residual

        # — Условия остановки ———————————————————————————————————
        if step < eps or residual < eps:
            return x_new, journal, "ok"

        x = x_new

    return x, journal, "max_iter"


# — Исходные данные Задачи 1 ——————————————————————————————————
b = np.array([6, 25, -11], dtype=float)
eps = 1e-10

systems = {
    "A1": np.array(
        [
            [10, -1, 2],
            [-1, 11, -1],
            [2, -1, 10],
        ],
        dtype=float,
    ),
    "A2": np.array(
        [
            [5, -1, 2],
            [-1, 6, -1],
            [2, -1, 5],
        ],
        dtype=float,
    ),
    "A3": np.array(
        [
            [3, -1, 2],
            [-1, 4, -1],
            [2, -1, 3],
        ],
        dtype=float,
    ),
}

summary_rows = []
journals = {}

for name, A in systems.items():
    print(f"\nМатрица {name}:")
    print(A)
    print("Проверка строгого диагонального преобладания:")
    strict_dom = True
    for i in range(len(A)):
        diag_val = abs(A[i, i])
        off_sum = np.sum(np.abs(A[i])) - diag_val
        dom = diag_val > off_sum
        strict_dom = strict_dom and dom
        print(
            f"  строка {i + 1}: |{A[i, i]:+.1f}| = {diag_val:.1f}, "
            f"сумма остальных = {off_sum:.1f} -> {'Да' if dom else 'Нет'}"
        )

    # Запуск jacobi
    x, journal, status = jacobi(A, b, eps=eps, max_iter=1000)
    journals[name] = journal
    n_iter = len(journal)

    # Спектральный радиус B_J = I - D^{-1} A
    D_inv = np.diag(1.0 / np.diag(A))
    B_J = np.eye(len(A)) - D_inv @ A
    rho = float(np.max(np.abs(np.linalg.eigvals(B_J))))

    # Теоретическая оценка числа итераций
    k_theor = np.log(eps) / np.log(rho)

    print(f"Статус: {status}, Итераций: {n_iter}, Решение: {np.round(x, 8)}")
    print(f"Невязка {np.linalg.norm(A @ x - b):.3e}")
    np.testing.assert_allclose(x, np.linalg.solve(A, b), atol=1e-9)
    summary_rows.append((name, strict_dom, n_iter, status, rho, k_theor))

# — Итоговая таблица ——————————————————————————————————————————
print("\nИтоговая таблица:")
print(
    f"{'Матрица':<8} | {'Доминирование':<14} | {'Итераций':<8} | "
    f"{'Статус':<8} | {'rho(B_J)':<10} | {'Теор. оценка k':<14}"
)
print("-" * 78)
for name, strict_dom, n_iter, status, rho, k_theor in summary_rows:
    dom_label = "Строгое" if strict_dom else "Не строгое"
    print(
        f"{name:<8} | {dom_label:<14} | {n_iter:<8} | "
        f"{status:<8} | {rho:<10.4f} | {k_theor:<14.2f}"
    )

# — График невязки для всех трёх систем на одном графике ——————
plt.figure(figsize=(8, 5))
styles = {
    "A1": ("steelblue", "o-"),
    "A2": ("darkorange", "s-"),
    "A3": ("crimson", "^-"),
}

for name, journal in journals.items():
    iters = [r["iter"] for r in journal]
    residuals = [r["residual"] for r in journal]
    color, marker = styles[name]
    plt.semilogy(
        iters,
        residuals,
        marker,
        color=color,
        lw=2,
        markersize=4,
        label=f"{name} (итераций: {len(journal)})",
    )

plt.xlabel("Итерация")
plt.ylabel(r"$\|Ax^{(k)} - b\|$")
plt.title("Сравнение скорости сходимости метода Якоби по невязке")
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(picture("compare.png"), dpi=140)
