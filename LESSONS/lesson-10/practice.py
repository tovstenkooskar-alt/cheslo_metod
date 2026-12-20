import numpy as np


def gauss_solve(A, b, pivoting=True, eps=1e-12):
    m = np.column_stack((A, b)).astype(float)
    print(m)
    n = len(b)
    swaps = 0
    for k in range(n):
        if pivoting:
            i = k + np.argmax(abs(m[k:, k]))
            if i != k:
                m[[i, k]] = m[[k, i]]
                swaps += 1
                print("Перестановка", i+1, k+1)
        if abs(m[k, k]) < eps:
            raise ValueError("Нулевой ведущий элемент")
        for i in range(k+1, n):
            factor = m[i, k]/m[k, k]
            m[i, k:] -= factor*m[k, k:]
        print("Шаг", k+1, m, sep="\n")
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i] = (m[i, -1] - m[i, i+1:n] @ x[i+1:])/m[i, i]
    return x, swaps


def check(A, b):
    A = np.array(A, float)
    print("Диагональ, сумма остальных")
    for i, row in enumerate(abs(A)):
        print(row[i], row.sum()-row[i])
    rank = np.linalg.matrix_rank(A)
    full = np.linalg.matrix_rank(np.column_stack((A, b)))
    print("det, cond, ранги", np.linalg.det(A), np.linalg.cond(A), rank, full)
    if rank < len(b):
        print("Нет решений" if full > rank else "Бесконечно много решений")
    for mode in [False, True]:
        try:
            x, swaps = gauss_solve(A, b, mode)
        except ValueError as err:
            print(err)
            continue
        ref = np.linalg.solve(A, b)
        print("Выбор, решение, перестановки, совпадение, ошибка")
        print(mode, x, swaps, np.allclose(x, ref), max(abs(x-ref)))
        print("Проверка", A @ x, "невязка", A @ x-b)

check([[1,2,3,4], [2,3,4,1], [3,4,1,2], [4,1,2,3]], [30,25,24,27])
for b in [[3,6], [3,7]]:
    check([[1,2], [2,4]], b)
for v in [2.000001, 2.000002]:
    check([[1,1], [1,1.000001]], [2,v])
