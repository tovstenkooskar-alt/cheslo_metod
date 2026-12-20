import numpy as np
import matplotlib.pyplot as plt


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
        print("Максимумы ошибок и отношение", ea, eb, ea/eb)
    else:
        plt.scatter(12, 23.1, marker="*", label="Измерение")
        for fn in [linear_interp, lagrange]:
            v = fn(x, y, 12)
            print(fn.__name__, round(v,1), abs(v-23.1), abs(v-23.1)/23.1*100)
            plt.scatter(12, v)
    plt.plot(s, linear_interp(x,y,s), label="Линейная")
    plt.plot(s, lagrange(x,y,s), label="Лагранж")
    plt.scatter(x, y, color="black", label="Узлы")
    plt.legend()
    plt.savefig(name+".png")
    plt.close()

compare(np.arange(5), np.array([1,2.718,7.389,20.086,54.598]), np.arange(0.5,4), np.exp, "exp")
s = np.linspace(-1,1,500)
fig, axes = plt.subplots(2,2,figsize=(10,7))
for n, ax in zip([4,8,12,16], axes.flat):
    x = np.linspace(-1,1,n+1)
    y = 1/(1+25*x*x)
    ref = 1/(1+25*s*s)
    p = lagrange(x,y,s)
    print(n, len(x), max(abs(p-ref)))
    ax.plot(s,ref,label="Точное")
    ax.plot(s,p,label=f"n={n}")
    ax.scatter(x,y)
    ax.legend()
fig.savefig("runge.png")
