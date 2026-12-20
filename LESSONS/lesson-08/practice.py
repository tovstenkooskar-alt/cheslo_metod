from pathlib import Path
import numpy as np
import math
import matplotlib.pyplot as plt


def picture(filename):
    folder = Path(__file__).resolve().parent / "img"
    folder.mkdir(exist_ok=True)
    return folder / filename


def bisection(f, a, b, eps=1e-12, max_iter=200):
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


def newton(f, df, x, eps=1e-12):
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


def secant(f, a, b, eps=1e-12):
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
            print(*row)
    print("Метод, корень, шаги")
    for name, (x, rows) in data:
        print(name, x, len(rows) - int(name == "Бисекция"))
    print("Отношение шагов", (len(data[0][1][1])-1)/len(data[1][1][1]))


def df(x):
    return 3*x*x-2


def g(x):
    return x**3-2*x+2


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


examples = [
    ("x³ − x − 1", lambda t: t**3-t-1, lambda t: 3*t*t-1, 1.5, (1, 1.5)),
    ("exp(x) − x − 2", lambda t: math.exp(t)-t-2, lambda t: math.exp(t)-1, 1, (0.5, 1.5)),
    ("sin(x) − 0.5x", lambda t: math.sin(t)-0.5*t, lambda t: math.cos(t)-0.5, 2, None),
]
for label, function, derivative, start, pair in examples:
    print(label)
    trials = [("Ньютон", newton(function, derivative, start, 1e-12))]
    if pair:
        trials.append(("Секущие", secant(function, *pair, eps=1e-12)))
    if function == examples[0][1]:
        trials.append(("Бисекция", bisection(function, 1, 2, 1e-12)))
    for method, (root, journal) in trials:
        assert root is not None and abs(function(root)) < 1e-11
        for row in journal:
            print(row[0], *(f"{float(v):.11g}" for v in row[1:]))
        steps = len(journal) - int(method == "Бисекция")
        print(f"{method}: x = {root:.12f}, шагов = {steps}")

plot_function(g, (-3, 3), (-2, -1), "x³ − 2x + 2", "start.png")
print("Ньютон из нуля", newton(g, df, 0))
compare(g, df, -2, -1)
