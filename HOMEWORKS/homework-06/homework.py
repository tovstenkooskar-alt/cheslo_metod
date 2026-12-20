from pathlib import Path
import numpy as np
import math
import matplotlib.pyplot as plt


def picture(filename):
    folder = Path(__file__).resolve().parent / "img"
    folder.mkdir(exist_ok=True)
    return folder / filename


def bisection(f, a, b, eps=1e-10, max_iter=200):
    if eps <= 0 or a >= b:
        raise ValueError("Нужны a < b и положительная точность")
    for endpoint in (a, b):
        if f(endpoint) == 0:
            return endpoint, [(0, a, b, endpoint, 0, b-a)]
    if f(a)*f(b) > 0:
        raise ValueError("Нет смены знака")
    journal = []
    for k in range(max_iter):
        c = (a+b)/2
        journal.append((k, a, b, c, f(c), b-a))
        if f(c) == 0 or b-a < eps:
            return c, journal
        if f(a)*f(c) < 0:
            b = c
        else:
            a = c
    raise RuntimeError("Превышено число шагов")


def f(x):
    return x**3-2*x-5


print("1.", f(2), f(3))
x, rows = bisection(f, 2, 3, 1e-6)
print("k a b c f(c) b-a")
for row in rows:
    print(row[0], *(f"{v:.12g}" for v in row[1:]))
print("Шагов и оценка", rows[-1][0], math.ceil(math.log2(1e6)))
if abs(f(x)) >= 1e-6:
    x, extra = bisection(f, rows[-1][1], rows[-1][2], 1e-8)
    print("Дополнительных делений", len(extra)-1)
    for k, a, b, c, value, width in extra[1:]:
        print(rows[-1][0]+k, a, b, c, value, width)
print(x, abs(f(x)))
assert abs(f(x)) < 1e-6


def g(x):
    return x**3-4*x


print("2. x, g(x)")
for x in np.arange(-3, 3.1, 0.5):
    print(x, g(x))
print("Отрезок, знаки на концах, корень, эталон, ошибка, шаги")
for a, b, exact in [(-3,-1,-2), (-1,1,0), (1,3,2), (-3,3,0)]:
    x, rows = bisection(g, a, b, 1e-8)
    print(a, b, g(a), g(b), x, exact, abs(x-exact), len(rows))


def h(x):
    return math.exp(x)-3*x


print("3.", h(0), h(1))
steps = []
values = [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]
print("eps k ширина невязка оценка")
for eps in values:
    x, rows = bisection(h, 0, 1, eps)
    k = rows[-1][0]
    steps.append(k)
    print(eps, k, rows[-1][-1], abs(h(x)), math.ceil(math.log2(1/eps)))
plt.semilogx(values, steps, "o-")
plt.xlabel("Точность")
plt.ylabel("Деления")
plt.grid(alpha=0.25)
plt.tight_layout()
plt.savefig(picture("steps.png"))
