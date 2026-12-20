import time
import numpy as np


def compare(name, loop, vector):
    times = []
    results = []
    for fn in [loop, vector]:
        best = float("inf")
        for i in range(3):
            start = time.perf_counter()
            result = fn()
            best = min(best, time.perf_counter()-start)
        times.append(best)
        results.append(result)
    assert np.allclose(*results)
    print(name, *[round(t*1000, 3) for t in times], round(times[0]/times[1], 2))


def center():
    means = [sum(col)/len(col) for col in m.T]
    return [[x-means[j] for j, x in enumerate(row)] for row in m]


def maximum():
    index = 0
    for i, x in enumerate(a):
        if x > a[index]:
            index = i
    return a[index], index


def loop_abs():
    b = a.copy()
    for i in range(len(b)):
        if b[i] < 0:
            b[i] = -b[i]
    return b


def numpy_abs():
    b = a.copy()
    np.abs(b, out=b)
    return b


rng = np.random.default_rng(42)
m = rng.normal(size=(100000, 10))
a = rng.normal(size=1000000)
print("Задача, цикл (мс), NumPy (мс), ускорение")
compare("5. Суммы", lambda: [sum(row) for row in m], lambda: m.sum(1))
compare("6. Центрирование", center, lambda: m-m.mean(0))
compare("7. Максимум", maximum, lambda: (a.max(), a.argmax()))
compare("8. Фильтр", lambda: [x for x in a if x > 0], lambda: a[a > 0])
compare("9. Модуль", loop_abs, numpy_abs)
compare("10. Интервал", lambda: [x for x in a if -1 < x < 1], lambda: a[(a > -1) & (a < 1)])
