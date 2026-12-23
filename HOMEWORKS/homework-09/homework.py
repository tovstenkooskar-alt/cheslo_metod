"""ДЗ 09: два критерия остановки и графики шага метода Якоби."""
from pathlib import Path

import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def jacobi_metrics(a, b, start, tolerance, limit):
    diagonal = np.diag(a)
    if np.any(diagonal == 0):
        raise ValueError("Нулевой элемент на диагонали")
    off_diagonal = a - np.diag(diagonal)
    x = np.array(start, dtype=float, copy=True)
    records = [(np.linalg.norm(a @ x - b), np.nan)]

    for _ in range(limit):
        update = (b - off_diagonal @ x) / diagonal
        residual = np.linalg.norm(a @ update - b)
        step = np.linalg.norm(update - x)
        records.append((residual, step))
        x = update
        if residual < tolerance and step < tolerance:
            return x, np.asarray(records), True
        if not np.isfinite(residual) or residual > 1e140:
            break
    return x, np.asarray(records), False


def describe(a):
    d = np.diag(a)
    rest = a - np.diag(d)
    strict = np.all(np.abs(d) > np.abs(rest).sum(axis=1))
    radius = max(np.abs(np.linalg.eigvals(-rest / d[:, None])))
    return strict, radius


def trace_plot(axes, trace, label):
    for axis, values, title in zip(axes, trace.T, ("Невязка", "Изменение решения")):
        axis.semilogy(values, label=label)
        axis.set(xlabel="Итерация", ylabel=title)
        axis.grid(alpha=0.25)


def main():
    directory = Path(__file__).resolve().parent / "img"
    directory.mkdir(exist_ok=True)
    print("Задача 1. Задача Пуассона на двух сетках")
    for n in (20, 50):
        h = 1 / (n + 1)
        points = h * np.arange(1, n + 1)
        a = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / h**2
        expected = points * (1 - points) / 2
        x, trace, converged = jacobi_metrics(a, np.ones(n), np.zeros(n), 1e-8, 20000)
        err = np.max(np.abs(x - expected))
        strict, radius = describe(a)
        print(f"Строгое преобладание во всех строках: {bool(strict)}")
        assert converged and err < 1e-8
        print(f"n={n}: итерации {len(trace) - 1}; ρ = {radius:.6f}; ошибка {err:.3g}")
        print(f"Невязка {trace[-1, 0]:.3g}; изменение решения {trace[-1, 1]:.3g}")

        fig, axes = plt.subplots(1, 3, figsize=(12, 4), constrained_layout=True)
        axes[0].plot(points, expected, label="Точное решение")
        axes[0].scatter(points, x, s=12, label="Якоби")
        axes[0].set(xlabel="x", ylabel="u(x)", title=f"Сетка из {n} узлов")
        axes[0].legend()
        trace_plot(axes[1:], trace, f"n={n}")
        fig.savefig(directory / f"grid{n}.png", dpi=150)
        plt.close(fig)

    print("\nЗадача 2. Перестановка строк и начальные приближения")
    a = np.array([[1, 2, -3, 1], [4, -1, 1, 2], [2, 3, 1, -1], [1, -2, 3, 5]], dtype=float)
    b = np.array([5, 0, 10, 3], dtype=float)
    starts = [("нули", np.zeros(4)), ("единицы", np.ones(4)),
              ("случайный", np.random.default_rng(0).normal(size=4))]
    cases = [([0, 1, 2, 3], "Исходная", False),
             ([1, 0, 3, 2], "Заданная перестановка", False),
             ([1, 2, 0, 3], "Порядок 2, 3, 1, 4", True)]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), constrained_layout=True)
    for order, title, should_converge in cases:
        matrix, rhs = a[order], b[order]
        strict, radius = describe(matrix)
        diag = np.abs(matrix.diagonal())
        print("|aᵢᵢ| и сумма остальных:", diag, np.abs(matrix).sum(axis=1)-diag)
        print(f"{title}: строгое диагональное преобладание {bool(strict)}, ρ = {radius:.5f}")
        for name, initial in (starts[:1] if title == "Исходная" else starts):
            x, trace, converged = jacobi_metrics(matrix, rhs, initial, 1e-10, 500)
            print(f"  {name}: {'сошлась' if converged else 'не сошлась'}, шагов {len(trace)-1}; "
                  f"невязка {trace[-1, 0]:.3g}; изменение {trace[-1, 1]:.3g}")
            assert converged == should_converge
            if converged:
                np.testing.assert_allclose(x, np.linalg.solve(matrix, rhs), atol=1e-9)
            if name == "нули":
                trace_plot(axes, trace, title)
    for axis in axes:
        axis.legend()
    fig.savefig(directory / "order.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
