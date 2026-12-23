import numpy as np

def forward_diff(y, h):
    res = np.full_like(y, np.nan)
    res[:-1] = (y[1:] - y[:-1]) / h
    return res

def backward_diff(y, h):
    res = np.full_like(y, np.nan)
    res[1:] = (y[1:] - y[:-1]) / h
    return res

def central_diff(y, h):
    res = np.full_like(y, np.nan)
    res[1:-1] = (y[2:] - y[:-2]) / (2 * h)
    return res

x = np.array([0.0, 0.1, 0.2, 0.3, 0.4])
y = np.array([0.0, 0.0998334, 0.1986693, 0.2955202, 0.3894183])

h = x[1] - x[0]
i = 2

a = forward_diff(y, h)[i]
b = backward_diff(y, h)[i]
c = central_diff(y, h)[i]

exact = np.cos(x[i])

print("cos(2.0) = ", round(exact, 7))
print("метод f(x) абс. ошибка отн. ошибка")

for name, d in [("Вперёд", a), ("Назад", b), ("Центр.", c)]:
    err = abs(d - exact)
    rel = err / abs(exact) * 100
    print(f"{name:9} {d:.6f} {err:.7f} {rel:.3f}%")

print("Центральная разность точнее так как имеет погрешность o (h**2) а односторонние разности 0(h).")
print("При усреднении сокращаются члены первого порядка по h.")
print("При уменьшении шага уменьшается ошибка усечения но возрастает ошибка округления.")
print("Оптимальный шаг обеспечивает минимальную суммарную погрешность.")
print("Вывод: центральная разность даёт наиболее точный результат.")

