"""ДЗ №4: четырнадцать упражнений с массивами NumPy."""

from decimal import Decimal

import numpy as np


a = np.arange(60).reshape(3, 4, 5)
print(1, a.shape, a.ndim, a.size, a.dtype, a.strides, a.flags.c_contiguous)
# 3 * 4 * 5 = 60. Шаги в байтах соответствуют блоку, строке и одному числу.


a = np.array([1, 2, 3, 4])
print(2, a/2, a//2, a/2.0, a.dtype, (a/2).dtype, (a//2).dtype, (a/2.0).dtype)
b = np.array([1, 2, 3], dtype=np.int8)
print(b+127, (b+127).dtype)
# Деление создаёт новый массив. В int8 после 127 идёт -128 из-за переполнения.


errors = {}
for dtype in (np.float32, np.float64):
    deviation = float(dtype(0.1)) - 0.1
    print("3. Разность с float Python:", repr(deviation), f"{deviation:.20e}")
    difference = abs(Decimal.from_float(float(dtype(0.1))) - Decimal("0.1"))
    errors[dtype] = difference
    print(3, dtype.__name__, f"{difference:.20e}")
print("Отношение ошибок:", f"{errors[np.float32]/errors[np.float64]:g}")
# Вычитаю точное десятичное значение, а не округлённый float.
# При вычитании близких чисел лучше оставить float64.


for a in [np.zeros((2, 3), dtype=t) for t in [np.float64, np.float32]] + [
        np.ones((2, 3), dtype=np.int16), np.full((2, 3), 7, dtype=np.uint8)]:
    print(4, a.dtype, a.nbytes)
memory_saved = (8 - 4) * 1000**2
print(f"Экономия: {memory_saved} байт ({memory_saved / 1024**2:.2f} МиБ, 50%)")


a = np.arange(24)
b = a
for shape in [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]:
    b = b.reshape(shape)
    print(5, b.shape, np.array_equal(a, b.ravel()))
# Для непрерывных данных достаточно изменить шаги. После перестановки осей иногда нужна копия.


M = np.arange(12).reshape(3, 4)
f = M.flatten()
r = M.ravel()
print(6, f.base is None, r.base is not None)
f[0] = 999
r[1] = 888
print(M)
# flatten даёт независимую копию. ravel здесь меняет исходный массив.


v = np.arange(5)
print(7, v[:, None].shape, v[None, :].shape, np.squeeze(v[:, None]).shape)
table = v[:, None] + v[None, :]
print("Форма транспонированного массива:", np.arange(6).reshape(2, 3).T.shape)
print("Таблица сумм:", table.shape)
print(table)
# Добавил ось для столбца и строки. squeeze убирает ось длины 1, сложение даёт таблицу сумм.


A = np.arange(6).reshape(2, 3)
B = A.T
print(8, B.shape, B, np.shares_memory(A, B), A.strides, B.strides)
B[0, 1] = 999
print(A)
# При транспонировании шаги поменялись местами, данные общие.


A = np.arange(6).reshape(2, 3)
B = np.arange(6).reshape(3, 2)
print(9, "A @ B", A @ B, "A.T @ B.T", A.T @ B.T, "A * A", A * A)
try:
    A * B
except ValueError:
    print("A * B: несовместимые формы", A.shape, B.shape)
D = np.diag([1, 2])
E = np.diag([3, 4])
print("Диагональные матрицы:", D*E, D @ E, np.array_equal(D*E, D @ E))
# Для A * B размеры 2 и 3 несовместимы. У @ совпадают внутренние размеры.


M = np.arange(12).reshape(3, 4)
for axis in [0, 1]:
    print(10, axis, M.sum(axis), M.mean(axis), M.argmax(axis))
small = np.array([[1, 2], [3, 4]])
print("Проверка на матрице 2×2:", small.sum(axis=0))
# По оси 0 получаю сумму, среднее и положение максимума каждого столбца. По оси 1 каждой строки.


X = np.random.default_rng(42).normal(size=(5, 3))
for keep in [False, True]:
    avg = X.mean(0, keepdims=keep)
    print(11, avg.shape, (X-avg).shape, X.std(1, keepdims=keep).shape)
Z = (X-X.mean(1, keepdims=True))/X.std(1, keepdims=True)
print(Z.mean(1), Z.std(1))
# Столбец (5, 1) можно вычесть из (5, 3). Вектор (5,) не подойдёт.


a = np.arange(10)
b = a[2:5]
b[0] = 999
c = a[2:5].copy()
c[0] = 111
print(12, a, c, "срез делит память:", np.shares_memory(a, b),
      "копия делит память:", np.shares_memory(a, c))
# Срез экономит память при чтении. Перед изменением выборки делаю копию.


a = np.random.default_rng(0).normal(size=20)
print(13, "положительные:", (a > 0).sum(), a[a > 0])
print("Между −1 и 1:", (np.abs(a) < 1).sum(), a[(a > -1) & (a < 1)])
print("Индексы 0, 5, 10, 15:", a[[0, 5, 10, 15]])
print("Выбросы:", a[np.abs(a) > 2])
nonnegative = a.copy()
nonnegative[nonnegative < 0] = 0
print("Отрицательные заменены нулями:", nonnegative)
# Выбрал каждое пятое значение. Объединять через & нужно две маски одинаковой формы.


X = np.random.default_rng(1).normal(size=(100, 3))
Z = (X-X.mean(0))/X.std(0)
D = np.linalg.norm(Z[:, None, :]-Z[None, :, :], axis=2)
print(14, Z.mean(0), Z.std(0), D.shape, np.allclose(D.diagonal(), 0), np.allclose(D, D.T))
