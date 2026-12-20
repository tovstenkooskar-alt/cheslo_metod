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
    if f:
        plt.plot(s, f(s), "k--", label="Точное")
        ea = max(abs(linear_interp(x,y,s)-f(s)))
        eb = max(abs(lagrange(x,y,s)-f(s)))
        print(f"Максимумы на плотной сетке: {ea:.6g}, {eb:.6g}; отношение: {ea/eb:.2f}")
        specified = np.asarray(points, dtype=float)
        true = f(specified)
        err_linear = np.max(np.abs(linear_interp(x, y, specified) - true))
        err_lagrange = np.max(np.abs(lagrange(x, y, specified) - true))
        ratio = f"{err_linear / err_lagrange:.2f}" if err_lagrange else "не определено"
        print(f"Максимумы в заданных точках: {err_linear:.6g}, {err_lagrange:.6g}; отношение: {ratio}")
    else:
        plt.scatter(12, 23.1, marker="*", label="Измерение")
        for fn, method in [(linear_interp, "Линейная"), (lagrange, "Лагранж")]:
            v = fn(x, y, 12)
            error = abs(v - 23.1)
            print(f"{fn.__name__}: {v:.4f} °C, ошибка {error:.4f} °C ({100 * error / 23.1:.4f} %)")
            plt.scatter(12, v, marker="D", label=f"{method}, 12 ч", zorder=5)
    plt.plot(s, linear_interp(x,y,s), label="Линейная")
    plt.plot(s, lagrange(x,y,s), label="Лагранж")
    plt.scatter(x, y, color="black", label="Узлы")
    plt.xlabel("x" if f else "Час")
    plt.ylabel("f(x)" if f else "Температура, °C")
    plt.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig(picture(name+".png"))
    plt.close()

compare(np.arange(0,3.1,0.5), np.array([1,1.649,2.718,4.482,7.389,12.182,20.086]),
        np.arange(0.25,3,0.5), np.exp, "exp")
x = np.arange(-2,2.1,0.5)
compare(x, abs(x), [-1.75,-0.75,-0.25,0.25,0.75,1.75], abs, "abs")
x = np.arange(0,24,2)
y = np.array([15.2,14.1,13.5,14.8,17.2,20.5,23.1,24,23.2,20.1,17.5,15.8])
x, y = x[x != 12], y[x != 12]
compare(x, y, [], None, "temperature")
print("Час | Линейная | Лагранж | Разница")
for t in [3, 7, 13, 19]:
    linear = linear_interp(x, y, t)
    polynomial = lagrange(x, y, t)
    print(f"{t:3} | {linear:8.4f} | {polynomial:7.4f} | {abs(linear - polynomial):7.4f}")
