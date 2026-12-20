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


def compare(f, df, a, b, x0=None):
    if x0 is None:
        x0 = a
    print("Границы", a, b, f(a), f(b))
    data = [("Бисекция", bisection(f, a, b)), ("Ньютон", newton(f, df, x0)),
            ("Секущие", secant(f, a, b))]
    for name, (x, rows) in data:
        columns = {"Ньютон": "k x f(x) f'(x) шаг", "Секущие": "k a b x f(x)",
                   "Бисекция": "k a b c f(c) длина"}
        print(name, columns[name])
        for row in rows:
            print(row[0], *(f"{v:.12g}" for v in row[1:]))
    assert max(x for _, (x, _) in data) - min(x for _, (x, _) in data) <= 1e-10
    print("Метод, корень, шаги")
    for name, (x, rows) in data:
        print(name, x, len(rows) - int(name == "Бисекция"))
    print("Отношение шагов", (len(data[0][1][1])-1)/len(data[1][1][1]))


def df(x):
    return 3*x*x-2


def g(x):
    return x**3-2*x+2


def f_first(x):
    return x**3 - 2*x - 5


def plot_function(function, domain, bracket, formula, filename):
    grid = np.linspace(*domain, 401)
    fig, axis = plt.subplots(figsize=(8, 4))
    axis.plot(grid, function(grid), label=formula)
    axis.axhline(0, color="0.35", linewidth=1)
    left, right = bracket
    axis.axvspan(left, right, color="#e1a34b", alpha=0.25, label=f"Отрезок [{left}, {right}]")
    axis.set(xlabel="x", ylabel="f(x)", xlim=domain)
    axis.grid(alpha=0.25)
    axis.legend()
    fig.tight_layout()
    fig.savefig(picture(filename), dpi=150)
    plt.close(fig)


plot_function(f_first, (-1, 3), (2, 3), "x³ − 2x − 5", "first-cubic.png")
compare(f_first, df, 2, 3)

plot_function(g, (-3, 3), (-2, -1), "x³ − 2x + 2", "start.png")
print("Ньютон из нуля", newton(g, df, 0))
compare(g, df, -2, -1)

for k in [0.5, 1, 2, 5]:
    def f(x):
        return math.cos(x)-k*x

    def derivative(x):
        return -math.sin(x)-k

    if k == 0.5:
        compare(f, derivative, 0, 2, x0=0.5)
        ref = bisection(f, 0, 2, 1e-15)[0]
        for eps in [1e-4, 1e-8, 1e-12]:
            x, rows = newton(f, derivative, 0.5, eps)
            print("eps, шаги, ошибка", eps, len(rows), abs(x-ref))
    x, rows = newton(f, derivative, 0.5)
    print("k, корень, шаги", k, x, len(rows))
