import math

def relative_error(approx, exact):
    dx = abs(exact - approx)
    return dx / abs(exact)

print("1. Пи и 3.14")
approx1 = 3.14
exact1 = math.pi
print("Абсолютная ошибка:", abs(exact1 - approx1))
print("Относительная ошибка:", relative_error(approx1, exact1))
print()

print("2. (0.1 + 0.2) и 0.3")
approx2 = 0.1 + 0.2
exact2 = 0.3
print("Абсолютная ошибка:", abs(exact2 - approx2))
print("Относительная ошибка:", relative_error(approx2, exact2))
print()

print("3. Сумма миллиона 0.1")
arr = []
for i in range(1000000):
    arr.append(0.1)

approx3 = 0.0
for value in arr:
    approx3 += value
exact3 = math.fsum(arr)
print("Абсолютная ошибка:", abs(exact3 - approx3))
print("Относительная ошибка:", relative_error(approx3, exact3))
print()
