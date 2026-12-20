import numpy as np

# %%
a = np.arange(60).reshape(3, 4, 5)
print(1, a.shape, a.ndim, a.size, a.dtype, a.strides, a.flags.c_contiguous)
# 3 * 4 * 5 = 60. Шаги в байтах соответствуют блоку, строке и одному числу.

# %%
a = np.array([1, 2, 3, 4])
print(2, a/2, a//2, a/2.0, a.dtype, (a/2).dtype, (a//2).dtype)
b = np.array([1, 2, 3], dtype=np.int8)
print(b+127, (b+127).dtype)
# Деление создаёт новый массив. В int8 после 127 идёт -128 из-за переполнения.

# %%
for dtype in [np.float32, np.float64]:
    d = float(dtype(0.1))-0.1
    print(3, repr(d), f"{d:.20e}")
# Для float64 разность нулевая, отношение не определено. Для графиков хватает float32.
# При вычитании близких чисел лучше оставить float64.

# %%
for a in [np.zeros((2, 3), dtype=t) for t in [np.float64, np.float32]] + [
        np.ones((2, 3), dtype=np.int16), np.full((2, 3), 7, dtype=np.uint8)]:
    print(4, a.dtype, a.nbytes)
print("Экономия", (8-4)*1000**2, "байт")

# %%
a = np.arange(24)
b = a
for shape in [(4, 6), (2, 3, 4), (2, 2, 6), (24,)]:
    b = b.reshape(shape)
    print(5, b.shape, np.array_equal(a, b.ravel()))
# Для непрерывных данных достаточно изменить шаги. После перестановки осей иногда нужна копия.

# %%
M = np.arange(12).reshape(3, 4)
f = M.flatten()
r = M.ravel()
print(6, f.base is None, r.base is not None)
f[0] = 999
r[1] = 888
print(M)
# flatten даёт независимую копию. ravel здесь меняет исходный массив.

# %%
v = np.arange(5)
print(7, v[:, None].shape, v[None, :].shape, np.squeeze(v[:, None]).shape)
print(v[:, None]+v[None, :])
# Добавил ось для столбца и строки. squeeze убирает ось длины 1, сложение даёт таблицу сумм.

# %%
A = np.arange(6).reshape(2, 3)
B = A.T
print(8, B.shape, B, B.base is not None, A.strides, B.strides)
B[0, 1] = 999
print(A)
# При транспонировании шаги поменялись местами, данные общие.

# %%
A = np.arange(6).reshape(2, 3)
B = np.arange(6).reshape(3, 2)
for m in [A @ B, A.T @ B.T, A*A]:
    print(9, m.shape, m)
D = np.diag([2, 3])
print(D*D, D @ D)
# Для A * B размеры 2 и 3 несовместимы. У @ совпадают внутренние размеры.

# %%
M = np.arange(12).reshape(3, 4)
for axis in [0, 1]:
    print(10, axis, M.sum(axis), M.mean(axis), M.argmax(axis))
print(M[:, 0].sum() == M.sum(0)[0])
# По оси 0 получаю сумму, среднее и положение максимума каждого столбца. По оси 1 каждой строки.

# %%
X = np.random.default_rng(42).normal(size=(5, 3))
for keep in [False, True]:
    avg = X.mean(0, keepdims=keep)
    print(11, avg.shape, (X-avg).shape, X.std(1, keepdims=keep).shape)
Z = (X-X.mean(1, keepdims=True))/X.std(1, keepdims=True)
print(Z.mean(1), Z.std(1))
# Столбец (5, 1) можно вычесть из (5, 3). Вектор (5,) не подойдёт.

# %%
a = np.arange(10)
b = a[2:5]
b[0] = 999
c = a[2:5].copy()
c[0] = 111
print(12, a, c)
# Срез экономит память при чтении. Перед изменением выборки делаю копию.

# %%
a = np.random.default_rng(0).normal(size=20)
print(13, len(a[a > 0]), len(a[(a > -1) & (a < 1)]), a[[0, 5, 10, 15]], a[abs(a) > 2])
a[a < 0] = 0
print(a)
# Выбрал каждое пятое значение. Объединять через & нужно две маски одинаковой формы.

# %%
X = np.random.default_rng(1).normal(size=(100, 3))
Z = (X-X.mean(0))/X.std(0)
D = np.linalg.norm(Z[:, None, :]-Z[None, :, :], axis=2)
print(14, Z.mean(0), Z.std(0), D.shape, np.allclose(D.diagonal(), 0), np.allclose(D, D.T))

# %%
raw = np.random.default_rng(42).normal(20, 2, (30, 4))
raw[7, 2] = 100
print(15, raw.shape, raw.dtype, raw.size)
mask = abs(raw-raw.mean(0)) > 3*raw.std(0)
print(mask.sum(), raw[mask])
raw[mask] = np.nan
x = np.where(np.isnan(raw), np.nanmean(raw, axis=0), raw)
print(x[mask], x.T.shape, np.array_equal(x.T.T, x))
print(x.ravel().shape, np.array_equal(x.ravel().reshape(30, 4), x))
print(x.mean(0), x.std(0))
z = (x-x.mean(0))/x.std(0)
print(z.mean(0), z.std(0))

# %%
a = np.array([50000], dtype=np.int32)
print(16, a**2, a.astype(np.int64)**2)
