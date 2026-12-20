from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def picture(filename):
    folder = Path(__file__).resolve().parent / "img"
    folder.mkdir(exist_ok=True)
    return folder / filename


def rotation(angle):
    a = np.radians(angle)
    return np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])


t = np.pi/2 + np.arange(7)*np.pi/3
p = np.array([np.cos(t), np.sin(t)])
fig, ax = plt.subplots(figsize=(7, 6))
for name, pts in [("Исходный", p), ("Поворот на 45°", rotation(45) @ p),
                  ("Отражение относительно y = x", p[::-1])]:
    ax.plot(*pts, "o-", label=name)
    print(name, "первая вершина", np.round(pts[:, 0], 6))
    np.testing.assert_allclose(np.linalg.norm(np.diff(pts), axis=0), 1)
ax.plot([-1, 1], [-1, 1], "--", color="0.6")
ax.set(aspect="equal", xlabel="x", ylabel="y", xlim=(-1.2, 1.2), ylim=(-1.2, 1.2))
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12))
ax.grid(alpha=0.2)
fig.tight_layout()
fig.savefig(picture("matrix.png"), dpi=140)
