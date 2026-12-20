import numpy as np
import matplotlib.pyplot as plt


def radius(A):
    B = np.eye(len(A))-A/A.diagonal()[:, None]
    return max(abs(np.linalg.eigvals(B)))


def jacobi(A, b, x0=None, eps=1e-10, max_iter=10000):
    d = A.diagonal()
    rest = A-np.diag(d)
    x = np.zeros(len(b)) if x0 is None else x0.copy()
    history = []
    print("Диагональ и суммы остальных", np.column_stack((abs(d), abs(rest).sum(1))))
    for k in range(max_iter):
        y = (b-rest @ x)/d
        residual = max(abs(A @ y-b))
        history.append((residual, max(abs(y-x))))
        x = y
        if residual < eps or residual > 1e50:
            break
    print("Радиус, итерации, невязка, шаг, статус", radius(A), len(history), *history[-1],
          "сошёлся" if residual < eps else "не сошёлся")
    return x, np.array(history)[:, 0]

for d in [10, 5, 3]:
    A = np.array([[d,-1,2], [-1,d+1,-1], [2,-1,d]])
    x, r = jacobi(A, np.array([6,25,-11]))
    print(x, "Оценка", np.log(1e-10)/np.log(radius(A)))
    plt.semilogy(r, label=f"d = {d}")
plt.legend()
plt.xlabel("Шаг")
plt.ylabel("Невязка")
plt.savefig("compare.png")
plt.close()
fig, ax = plt.subplots(1, 2, figsize=(10, 4))
for a in [0.5, 0.8, 0.9, 0.99, 1, 1.01, 1.1, 1.5]:
    A = np.array([[1,a], [a,1]])
    x, r = jacobi(A, np.ones(2), max_iter=200)
    print(a, x, 1/(1+a))
    if a in [0.99, 1.01]:
        ax[1].semilogy(r, label=str(a))
ax[1].legend()
ax[1].set(xlabel="Шаг", ylabel="Невязка")
a = np.linspace(0, 2, 101)
ax[0].plot(a, a)
ax[0].plot(1, 1, "ro")
ax[0].set(xlabel="α", ylabel="ρ")
fig.savefig("radius.png")
