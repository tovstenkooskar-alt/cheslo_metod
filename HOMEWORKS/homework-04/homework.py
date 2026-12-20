import numpy as np
from time import perf_counter


def loop_version(mat):
    n, k = mat.shape
    sums = [0.0]*n
    values = list(mat[0])
    indices = [0]*k
    for i in range(n):
        for j in range(k):
            x = mat[i, j]
            sums[i] += x
            if x > values[j]:
                values[j] = x
                indices[j] = i
    return sums, values, indices


def numpy_version(mat):
    return mat.sum(1), mat.max(0), mat.argmax(0)


def measure(fn, m):
    best = float("inf")
    for i in range(3):
        start = perf_counter()
        result = fn(m)
        best = min(best, perf_counter()-start)
    return result, best


m = np.random.default_rng(42).normal(size=(200000, 5))
a, t1 = measure(loop_version, m)
b, t2 = measure(numpy_version, m)
print("Цикл и NumPy, мс", t1*1000, t2*1000, "ускорение", t1/t2)
print("Суммы, максимумы, индексы", np.allclose(a[0], b[0]), np.allclose(a[1], b[1]), np.array_equal(a[2], b[2]))
print(b[0][:5], b[1], b[2])
