import numpy as np


def print_augmented(A, b, title=""):
    """Печатает расширенную матрицу [A | b]."""
    if title:
        print(f"\n{title}")
    n = len(A)
    for i in range(n):
        row = " ".join(f"{A[i][j]:9.4f}" for j in range(n))
        print(f"[ {row} | {b[i]:9.4f} ]")


def gauss_solve(A, b, pivoting=True, verbose=True, eps=1e-12):
    A = [list(map(float, row)) for row in A]
    b = [float(val) for val in b]
    n = len(A)
    swaps = 0
    journal = []

    if verbose:
        name = "с pivoting" if pivoting else "без pivoting"
        print_augmented(A, b, f"Исходная матрица [A | b] ({name})")

    for k in range(n):
        pivot = max(range(k, n), key=lambda i: abs(A[i][k])) if pivoting else k
        if abs(A[pivot][k]) < eps:
            raise ValueError("Матрица вырождена или близка к вырожденной")

        if pivoting and pivot != k:
            A[k], A[pivot] = A[pivot], A[k]
            b[k], b[pivot] = b[pivot], b[k]
            swaps += 1
            msg = f"Шаг {k+1}: меняем строки {k+1} и {pivot+1}"
            journal.append(msg)
            if verbose:
                print(f"\n{msg}")
                print_augmented(A, b)

        for i in range(k + 1, n):
            factor = A[i][k] / A[k][k]
            if abs(factor) < eps:
                continue
            for j in range(k, n):
                A[i][j] -= factor * A[k][j]
            b[i] -= factor * b[k]
            msg = f"Шаг {k+1}: R{i+1} = R{i+1} - ({factor:.4f}) * R{k+1}"
            journal.append(msg)
            if verbose:
                print(f"\n{msg}")
                print_augmented(A, b)

    x = [0.0] * n
    if verbose:
        print("\nОбратная подстановка:")
    for i in range(n - 1, -1, -1):
        s = sum(A[i][j] * x[j] for j in range(i + 1, n))
        x[i] = (b[i] - s) / A[i][i]
        msg = f"x{i+1} = ({b[i]:.4f} - {s:.4f}) / {A[i][i]:.4f} = {x[i]:.4f}"
        journal.append(msg)
        if verbose:
            print(msg)

    return x, swaps, journal


A1 = [
    [1, 2, 3, 4],
    [2, 3, 4, 1],
    [3, 4, 1, 2],
    [4, 1, 2, 3],
]
b1 = [30, 25, 24, 27]

A1_np = np.array(A1, dtype=float)
b1_np = np.array(b1, dtype=float)

print("det A       =", np.linalg.det(A1_np))
print("rank(A)     =", np.linalg.matrix_rank(A1_np))
print("cond(A)     =", np.linalg.cond(A1_np))
print("rank([A|b]) =", np.linalg.matrix_rank(np.column_stack([A1_np, b1_np])))

x_no_piv, swaps_no_piv, log_no_piv = gauss_solve(A1, b1, pivoting=False, verbose=True)
x_piv, swaps_piv, log_piv = gauss_solve(A1, b1, pivoting=True, verbose=True)

print("\nЖурнал (без pivoting):")
for i, step in enumerate(log_no_piv, 1):
    print(f"{i}. {step}")

print("\nЖурнал (с pivoting):")
for i, step in enumerate(log_piv, 1):
    print(f"{i}. {step}")

x_np = np.linalg.solve(A1_np, b1_np)

print("\nБез pivoting:", [round(v, 6) for v in x_no_piv], "| перестановок:", swaps_no_piv)
print("С pivoting:  ", [round(v, 6) for v in x_piv], "| перестановок:", swaps_piv)
print("NumPy:       ", [round(float(v), 6) for v in x_np])
print("Совпадает с NumPy (без pivoting):", np.allclose(x_no_piv, x_np))
print("Совпадает с NumPy (с pivoting):  ", np.allclose(x_piv, x_np))

print("\nПроверка подстановкой:")
for i in range(len(A1)):
    lhs = sum(A1[i][j] * x_piv[j] for j in range(len(A1)))
    print(f"Ур.{i+1}: {lhs:.6f} (должно быть {b1[i]})")