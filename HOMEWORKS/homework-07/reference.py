"""Render the first cubic from the Newton and secant homework."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


def polynomial(x):
    return x**3 - 2*x - 5


def main():
    x = [-1 + i / 100 for i in range(401)]
    y = [polynomial(v) for v in x]
    lo, hi = 2, 3
    assert polynomial(lo) < 0 < polynomial(hi)
    fig, axis = plt.subplots(figsize=(8, 4))
    axis.plot(x, y, label="f(x) = x³ − 2x − 5")
    axis.axhline(0, color="0.35", linewidth=1)
    axis.axvspan(lo, hi, color="#e1a34b", alpha=0.25, label="Sign-change interval [2, 3]")
    axis.scatter([lo, hi], [polynomial(lo), polynomial(hi)], color="#a45b26", zorder=3)
    axis.set(xlabel="x", ylabel="f(x)", xlim=(-1, 3))
    axis.grid(alpha=0.25)
    axis.legend()
    fig.tight_layout()
    output = Path(__file__).with_name("first-cubic.png")
    fig.savefig(output, dpi=150)
    plt.close(fig)
    print(f"f(2) = {polynomial(lo)}, f(3) = {polynomial(hi)}; saved {output.name}")


if __name__ == "__main__":
    main()
