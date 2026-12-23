from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def picture(filename):
    folder = Path(__file__).resolve().parent / "img"
    folder.mkdir(exist_ok=True)
    return folder / filename


def linear_interp(x, y, t):
    i = np.clip(np.searchsorted(x, t)-1, 0, len(x)-2)
    return y[i]+(y[i+1]-y[i])*(t-x[i])/(x[i+1]-x[i])


def lagrange(x, y, t):
    result = 0
    for i in range(len(x)):
        term = y[i]
        for j in range(len(x)):
            if i != j:
                term = term*(t-x[j])/(x[i]-x[j])
        result += term
    return result


def compare(x, y, points, f, name):
    s = np.linspace(x[0], x[-1], 500)
    print("Узлы", x, y)
    print("x, точное, линейная, ошибка, Лагранж, ошибка")
    for t in points:
        a = linear_interp(x, y, t)
        b = lagrange(x, y, t)
        print(t, f(t), a, abs(a-f(t)), b, abs(b-f(t)))
    assert np.allclose(linear_interp(x, y, s), np.interp(s, x, y))
    assert np.allclose(lagrange(x, y, x), y)
    plt.plot(s, f(s), "k--", label="Точное")
    ea = max(abs(linear_interp(x,y,s)-f(s)))
    eb = max(abs(lagrange(x,y,s)-f(s)))
    print("Максимумы ошибок и отношение", ea, eb, ea/eb)
    plt.plot(s, linear_interp(x,y,s), label="Линейная")
    plt.plot(s, lagrange(x,y,s), label="Лагранж")
    plt.scatter(x, y, color="black", label="Узлы")
    plt.xlabel("x")
    plt.ylabel("Значение функции")
    plt.legend()
    plt.savefig(picture(name+".png"))
    plt.close()

compare(np.arange(5), np.array([1,2.718,7.389,20.086,54.598]), np.arange(0.5,4), np.exp, "exp")
