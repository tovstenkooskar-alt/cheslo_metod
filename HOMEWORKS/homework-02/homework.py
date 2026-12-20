import math
import sys
import random
import numpy as np
import matplotlib.pyplot as plt
from mpmath import mp

mp.dps = 60


def error(x, exact):
    return float(abs(float(x) - exact) / abs(exact))


def compare(x, bad, good, exact):
    e1 = error(bad, exact)
    e2 = error(good, exact)
    print(f"{x:g} {bad:.10g} {good:.10g} {float(exact):.10g} {e1:.3e} {e2:.3e}")
    return e1, e2


print("1. Обусловленность")
for x, f, df in [(1e-8, math.sqrt, lambda x: 0.5/math.sqrt(x)),
                 (1.001, math.log, lambda x: 1/x),
                 (1.000001, lambda x: x-1, lambda x: 1),
                 (math.pi/2, math.sin, math.cos)]:
    print(x, abs(x*df(x)/f(x)))
a = 1+1e-8
b = 1
delta = 1e-9
print("2. Прогноз и эксперимент", a/(a-b), b/(a-b), ((a*(1+delta)-b)/(a-b)-1)/delta)
print("3. eps, корни, сдвиг, отношение")
prev = None
for eps in [1e-2, 1e-4, 1e-6]:
    d = math.sqrt(eps)
    print(eps, 1-d, 1+d, d, prev/d if prev else "-")
    prev = d
print("4. f(x) = x, обусловленность 1")
for x in [0.1, 1.0, 3.0, 10.0, 1000.0]:
    print(x, (x+1e16)-1e16, x)
print("4–5. Аргумент, прямой способ, устойчивый, эталон, две ошибки")
for b in [10**4, 10**8, 10**12]:
    r = math.sqrt(b*b-4)
    compare(b, (-b+r)/2, -2/(b+r), (-b+mp.sqrt(b*b-4))/2)

print("6. Косинус")
for x in [1e-2, 1e-4, 1e-6, 1e-8, 1e-10]:
    compare(x, (1-math.cos(x))/x**2, 2*(math.sin(x/2)/x)**2, (1-mp.cos(x))/mp.mpf(x)**2)

print("7, 12, 15. Корни")
xs = np.logspace(2, 16, 15)
bad = []
good = []
for x in xs:
    r = math.sqrt(x+1) + math.sqrt(x)
    e1, e2 = compare(x, math.sqrt(x+1)-math.sqrt(x), 1/r, mp.sqrt(mp.mpf(x)+1)-mp.sqrt(x))
    bad.append(e1)
    good.append(e2)
print("Наклон", np.polyfit(np.log10(xs), np.log10(bad), 1)[0])
plt.loglog(xs, bad, "o-", label="Разность")
plt.loglog(xs, good, ".-", label="Дробь")
plt.loglog(xs, xs*math.ulp(1.0), "--", label="εx")
plt.xlabel("x")
plt.ylabel("Относительная ошибка")
plt.legend()
plt.savefig("roots.png")
print("8. Логарифм")
for x in [1e-2, 1e-8, 1e-12, 1e-16]:
    compare(x, math.log(1+x), math.log1p(x), mp.log(1+mp.mpf(x)))
print("9. n, ошибки цикла, sum и fsum")
for n in [10**5, 10**6, 10**7]:
    arr = 1/np.arange(1, n+1, dtype=float)
    total = 0.0
    for v in arr:
        total += float(v)
    ref = mp.harmonic(n)
    print(n, [error(t, ref) for t in (total, sum(map(float, arr)), math.fsum(arr))])
print("10. Тип, x и ошибки двух алгоритмов")
for dtype in [np.float32, np.float64]:
    for x in [dtype(0.01), dtype(0.0001), dtype(1e-8)]:
        print(dtype.__name__, end=" ")
        z = mp.mpf(float(x))
        compare(x, (1-np.cos(x))/x**2, 2*(np.sin(x/2)/x)**2, (1-mp.cos(z))/z**2)
print("11. Сравнение двух логарифмов")
x = 1e-16
p = math.log(1+x)
q = math.log2(1+x)*math.log(2)
print(p == q, p, q, mp.log1p(x), error(p, mp.log1p(x)), error(q, mp.log1p(x)))
print("13. Суммы", sys.version, np.__version__)
for seed in [42, 42, 43]:
    random.seed(seed)
    for arr in [[random.random() for i in range(100000)], np.random.default_rng(seed).random(100000).tolist()]:
        print(seed, sum(arr), math.fsum(arr), np.sum(arr))
print("14. Границы")
for x in [1e300, 1e-300, 1e-320, 0.0]:
    print(x, x*x, x/2, x+1, math.ulp(x))
print("Последний элемент, цикл и fsum")
arr = []
for x in [1e300, 1e-300, 0.0, 1e-320, float("inf"), float("nan")]:
    arr.append(x)
    s = 0.0
    for value in arr:
        s += value
    print(x, s, math.fsum(arr))
print("16. Малый корень")
b = 10**12
r = math.sqrt(b*b-4)
print((-b+r)/2, -2/(b+r))
