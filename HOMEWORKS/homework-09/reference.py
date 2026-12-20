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
        if not np.isfinite(residual) or residual > 1e50:
            break
    return x, np.asarray(records), False


def main():
    directory = Path(__file__).resolve().parent
    a = np.array([[1, 2, -3, 1], [4, -1, 1, 2], [2, 3, 1, -1], [1, -2, 3, 5]], dtype=float)
    b = np.array([5, 0, 10, 3], dtype=float)
    fig, axes = plt.subplots(2, 2, figsize=(10, 7), constrained_layout=True)

    for n in (20, 50):
        h = 1 / (n + 1)
        points = h * np.arange(1, n + 1)
        grid = (2 * np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)) / h**2
        x, trace, converged = jacobi_metrics(grid, np.ones(n), np.zeros(n), 1e-8, 20000)
        err = np.max(np.abs(x - points * (1 - points) / 2))
        assert converged and err < 1e-8
        print(f"n={n}: шагов={len(trace) - 1}, ошибка={err:.3g}, "
              f"невязка={trace[-1, 0]:.3g}, шаг={trace[-1, 1]:.3g}")
        axes[0, 0].semilogy(trace[:, 0], label=f"n={n}")
        axes[0, 1].semilogy(trace[:, 1], label=f"n={n}")

    for order, title in (([0, 1, 2, 3], "Исходная"), ([1, 0, 3, 2], "1↔2, 3↔4")):
        matrix, rhs = a[order], b[order]
        diag = np.abs(np.diag(matrix))
        dominant = bool(np.all(2 * diag > np.sum(np.abs(matrix), axis=1)))
        print(f"{title}: строгое диагональное преобладание = {dominant}")
        starts = {"нули": np.zeros(4)}
        if title != "Исходная":
            starts.update({"единицы": np.ones(4),
                           "случайный": np.random.default_rng(0).normal(size=4)})
        for name, start in starts.items():
            _, trace, converged = jacobi_metrics(matrix, rhs, start, 1e-10, 500)
            print(f"  {name}: шагов={len(trace)-1}; сходимость = {converged}")
            assert not converged
            if name == "нули":
                axes[1, 0].semilogy(trace[:, 0], label=title)
                axes[1, 1].semilogy(trace[:, 1], label=title)

    for row, name in zip(axes, ("Сетки", "Система 4×4")):
        for axis, quantity in zip(row, ("Невязка", "Норма изменения решения")):
            axis.set(title=f"{name}: {quantity}", xlabel="Итерация")
            axis.grid(alpha=0.25)
            axis.legend()
    fig.savefig(directory / "reference_convergence.png", dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
