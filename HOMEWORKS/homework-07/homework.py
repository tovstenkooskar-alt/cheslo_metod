import math
import matplotlib.pyplot as plt
import numpy as np


def bisection(f, a, b, eps=1e-10, max_iter=200):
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


def newton(f, df, x, eps=1e-10):
    rows = []
    for i in range(100):
        if df(x) == 0:
            return None, rows
        y = x-f(x)/df(x)
        rows.append((i+1, x, f(x), df(x), y-x))
        if abs(y-x) < eps or f(y) == 0:
            return y, rows
        if len(rows) >= 2 and y == rows[-2][1]:
            return None, rows
        x = y
    return None, rows


def secant(f, a, b, eps=1e-10):
    rows = []
    for i in range(100):
        if f(b) == f(a):
            return None, rows
        y = b-f(b)*(b-a)/(f(b)-f(a))
        rows.append((i+1, a, b, y, f(y)))
        if abs(y-b) < eps or f(y) == 0:
            return y, rows
        a, b = b, y
    return None, rows


def compare(f, df, a, b):
    print("Границы", a, b, f(a), f(b))
    data = [("Бисекция", bisection(f, a, b)), ("Ньютон", newton(f, df, a)),
            ("Секущие", secant(f, a, b))]
    for name, (x, rows) in data:
        print(name)
        for row in rows:
            print(*row)
    print("Метод, корень, шаги")
    for name, (x, rows) in data:
        print(name, x, len(rows) - int(name == "Бисекция"))
    print("Отношение шагов", (len(data[0][1][1])-1)/len(data[1][1][1]))


def df(x):
    return 3*x*x-2


def g(x):
    return x**3-2*x+2


compare(lambda x: x**3-2*x-5, df, 2, 3)

t = np.linspace(-3, 3, 301)
plt.plot(t, g(t))
plt.axhline(0, color="black")
plt.grid()
plt.savefig("start.png")
plt.close()
print("Ньютон из нуля", newton(g, df, 0))
compare(g, df, -2, -1)

for k in [0.5, 1, 2, 5]:
    def f(x):
        return math.cos(x)-k*x

    def derivative(x):
        return -math.sin(x)-k

    if k == 0.5:
        compare(f, derivative, 0, 2)
        ref = bisection(f, 0, 2, 1e-15)[0]
        for eps in [1e-4, 1e-8, 1e-12]:
            x, rows = newton(f, derivative, 0, eps)
            print("eps, шаги, ошибка", eps, len(rows), abs(x-ref))
    x, rows = newton(f, derivative, 0)
    print("k, корень, шаги", k, x, len(rows))
