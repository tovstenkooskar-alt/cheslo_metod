"""Метод Гаусса и чувствительность линейных систем."""
import numpy as np


def gaussian(matrix, rhs, pivot=True, show_steps=False):
    """Решает квадратную систему прямым и обратным ходом."""
    n = len(rhs)
    work = np.column_stack((matrix, rhs)).astype(float)
    swaps = 0

    for column in range(n):
        best = column
        if pivot:
            best += np.argmax(np.abs(work[column:, column]))
        if abs(work[best, column]) < 1e-12:
            raise ValueError("Нулевой ведущий элемент: единственное решение не найдено.")
        if best != column:
            work[[column, best]] = work[[best, column]]
            swaps += 1
            if show_steps:
                print(f"Перестановка строк {column + 1} и {best + 1}")
        for row in range(column + 1, n):
            multiplier = work[row, column] / work[column, column]
            work[row, column:] -= multiplier * work[column, column:]
            work[row, column] = 0.0
        if show_steps:
            print(f"Прямой ход, столбец {column + 1}:\n{work}")

    x = np.empty(n)
    for row in reversed(range(n)):
        rhs_reduced = work[row, -1] - work[row, row + 1:n] @ x[row + 1:n]
        x[row] = rhs_reduced / work[row, row]
        if show_steps:
            print(f"Обратный ход: x{row + 1} = {x[row]:.9g}")
    return x, swaps


def classify(a, b):
    augmented = np.column_stack((a, b))
    rank_a = np.linalg.matrix_rank(a)
    rank_ab = np.linalg.matrix_rank(augmented)
    condition = np.inf if rank_a < len(b) else np.linalg.cond(a)
    print(f"[A | b]:\n{augmented}")
    print(f"det(A) = {np.linalg.det(a):.9g}; rank(A) = {rank_a}; "
          f"rank([A | b]) = {rank_ab}; cond(A) = {condition:.9g}")
    if rank_a != rank_ab:
        return "Система несовместна"
    if rank_a < len(b):
        return "Бесконечно много решений"
    return "Единственное решение"


def compare(a, b, show_steps=False):
    print(classify(a, b))
    full_rank = np.linalg.matrix_rank(a) == len(b)
    expected = np.linalg.solve(a, b) if full_rank else None
    if expected is not None:
        print("NumPy:", expected)
    for pivots in (False, True):
        title = "С выбором ведущего" if pivots else "Без выбора ведущего"
        print(title)
        try:
            answer, swaps = gaussian(a, b, pivots, show_steps)
        except ValueError as error:
            print(error)
            continue
        print(f"x = {answer}; перестановок: {swaps}")
        print(f"A @ x = {a @ answer}; невязка: {np.linalg.norm(a @ answer - b):.3g}")
        if expected is not None:
            np.testing.assert_allclose(answer, expected, rtol=1e-8, atol=1e-8)
            print(f"Разница с NumPy: {np.linalg.norm(answer - expected):.3g}")


def main():
    np.set_printoptions(precision=7, suppress=True)
    print("Задача 1. Сравнение двух вариантов метода Гаусса")
    a = np.array([[1, 2, 3, 4], [2, 3, 4, 1], [3, 4, 1, 2], [4, 1, 2, 3]], dtype=float)
    compare(a, np.array([30, 25, 24, 27], dtype=float), show_steps=True)

    print("\nЗадача 2. Совместность и чувствительность решения")
    singular = np.array([[1, 2], [2, 4]], dtype=float)
    near = np.array([[1, 1], [1, 1.000001]], dtype=float)
    for name, a, b in (
        ("A: совместная вырожденная", singular, np.array([3, 6])),
        ("B: несовместная вырожденная", singular, np.array([3, 7])),
        ("C: почти вырожденная", near, np.array([2, 2.000001])),
    ):
        print("\n" + name)
        compare(a, b)

    base = np.array([2.0, 2.000001])
    noisy = np.array([2.0, 2.000002])
    exact = np.array([1.0, 1.0])
    x_base, _ = gaussian(near, base)
    x_noisy, _ = gaussian(near, noisy)
    np.testing.assert_allclose(x_base, exact, atol=1e-8)
    np.testing.assert_allclose(x_noisy, [0.0, 2.0], atol=1e-8)
    print(f"\nВручную: x = {exact}; ошибка: {np.linalg.norm(x_base - exact):.3g}")
    print(f"После изменения b: x = {x_noisy}")
    print(f"||Δb||₂ = {np.linalg.norm(noisy - base):.3g}; "
          f"||Δx||₂ = {np.linalg.norm(x_noisy - x_base):.6g}")
    print("При det(A)=0 единственного решения нет. Малый ненулевой det(A)"
          " не исключает единственного решения; чувствительность оцениваем по cond(A).")


if __name__ == "__main__":
    main()
