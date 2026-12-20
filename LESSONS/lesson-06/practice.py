import numpy as np
import matplotlib.pyplot as plt


def rotation(angle):
    a = np.radians(angle)
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


t = np.pi/2 + np.arange(7)*np.pi/3
p = np.array([np.cos(t), np.sin(t)])
fig, ax = plt.subplots(1, 2, figsize=(11, 5))
for name, pts in [("Исходный", p), ("Поворот", rotation(45) @ p), ("Отражение", p[::-1])]:
    ax[0].plot(*pts, "o-", label=name)
x = np.random.default_rng(42).uniform(-2, 2, (2, 200))
x = np.vstack([x, np.ones(200)])
S = np.diag([1.5, 0.5, 1])
R = np.eye(3)
R[:2, :2] = rotation(60)
T = np.array([[1, 0, 1], [0, 1, -1], [0, 0, 1]])
y = T @ R @ S @ x
z = np.linalg.inv(S) @ R.T @ np.linalg.inv(T) @ y
print("Восстановление", np.allclose(x, z, atol=1e-12, rtol=0), abs(x-z).max())
print("Прямой порядок", np.allclose(x, np.linalg.inv(T) @ R.T @ np.linalg.inv(S) @ y))
for name, a, marker in [("До", x, "o"), ("После", y, "."), ("Обратно", z, "+")]:
    ax[1].scatter(*a[:2], marker=marker, label=name, s=12)
for a in ax:
    a.axis("equal")
    a.legend()
plt.savefig("matrix.png")
