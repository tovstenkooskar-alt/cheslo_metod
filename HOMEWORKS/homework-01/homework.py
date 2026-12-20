import math
import random
from decimal import Decimal
import numpy as np
import matplotlib.pyplot as plt


def relative_error(approx, exact):
    if exact == 0:
        return float("inf")
    return abs(approx - exact) / abs(exact)


def errors(x, exact):
    print(x, abs(x - exact), relative_error(x, exact))


def loop_sum(a):
    s = 0.0
    for x in a:
        s += x
    return s


print("1–3. Значение, абсолютная и относительная ошибки")
for x, exact in [(3.14, math.pi), (2.718, math.e), (9.8, 9.81), (0.333, 1/3),
                 (1247, 1250), (9.7, 10), (1, 0)]:
    errors(x, exact)
print("4. Границы", 47.3 / 1.001, 47.3 / 0.999)
print("5. Температура до", 0.3 / 0.005)
print("6. Число значащих цифр")
for x in ["0.004520", "1200", "1.200", "10.03", "0.03050", "250000"]:
    digits = x.replace(".", "").lstrip("0")
    if "." not in x:
        digits = digits.rstrip("0")
    print(x, len(digits))
print("7.", round(4.738291, 2), "± 0.02")
print("8.", [round(x) for x in [0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5]])
random.seed(42)
a = [random.randrange(10) + 0.5 for i in range(10**6)]
print("Сдвиг вверх и к чётному", sum(map(math.ceil, a))-sum(a), sum(map(round, a))-sum(a))
print("9. Гармоническая сумма")
a = [1/k for k in range(1, 101)]
s = math.fsum(a)
rounded = sum(round(x, 3) for x in a)
errors(loop_sum(a), s)
errors(rounded, s)
print("Рост ошибки", abs(rounded-s)/abs(loop_sum(a)-s) if loop_sum(a) != s else "у цикла нулевая ошибка")
x = 0.1 + 0.2
print("10.", x == 0.3, math.isclose(x, 0.3))
errors(x, 0.3)
print("11. Вычитание")
errors((1 + 1e-15) - 1, 1e-15)
b = 1e8
r = math.sqrt(b*b - 4)
print("Малый корень напрямую", (-b+r)/2)
print("Оба корня", (-b-r)/2, -2/(b+r))
from decimal import localcontext
with localcontext() as ctx:
    ctx.prec = 55
    ref = (-Decimal(b)+(Decimal(b)**2-4).sqrt())/2
    for value in [(-b+r)/2, -2/(b+r)]:
        print("Относительная ошибка", abs(Decimal(value)/ref-1))
print("12. Миллион десятых")
a = [0.1]*10**6
for fn in [loop_sum, sum, math.fsum]:
    errors(fn(a), 1e5)
print("13. Порядок сложения")
a = [1e-10]*500000 + [1e6]*500000
exact = math.fsum(a)
for data in [a, a[::-1], random.sample(a, len(a))]:
    errors(loop_sum(data), exact)
print("14. Накопление ошибки")
x = 1
delta = []
for k in range(1, 10001):
    x *= 1.0001
    delta.append(relative_error(x, math.exp(k*math.log(1.0001))))
for eps in [1e-9, 1e-6, 1e-3]:
    print(eps, next((i for i, d in enumerate(delta, 1) if d > eps), "не превышен"))
print(x, max(delta))
plt.plot(range(1, 10001), delta)
plt.xlabel("Шаг")
plt.ylabel("Относительная ошибка")
plt.savefig("error.png", bbox_inches="tight")
print("15. Рубли")
money = 0.0
total = Decimal(0)
cent = Decimal("0.01")
kopecks = 0
for i in range(10**6):
    money += 0.01
    total += cent
    kopecks += 1
print(money, total, kopecks/100, money-10000)
print("16. Среднее и отклонение в единицах машинного эпсилон")
a = [random.random() for i in range(100000)]
for x in [loop_sum(a)/len(a), sum(a)/len(a), math.fsum(a)/len(a), np.mean(a)]:
    print(x, abs(x-math.fsum(a)/len(a))/math.ulp(1.0))
