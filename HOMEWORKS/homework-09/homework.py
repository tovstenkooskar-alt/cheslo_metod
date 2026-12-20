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

for n in [20, 50]:
    h = 1/(n+1)
    t = np.arange(1, n+1)*h
    A = (2*np.eye(n)-np.eye(n, k=1)-np.eye(n, k=-1))/h**2
    exact = t*(1-t)/2
    x, r = jacobi(A, np.ones(n), eps=1e-8, max_iter=20000)
    print(n, "Ошибка", max(abs(x-exact)))
    fig, ax = plt.subplots(1, 2, figsize=(10, 4))
    ax[0].plot(t, exact, label="Точное")
    ax[0].plot(t, x, ".", label="Якоби")
    ax[0].legend()
    ax[1].semilogy(r)
    ax[1].set(xlabel="Шаг", ylabel="Невязка")
    fig.savefig(f"grid{n}.png")
    plt.close(fig)

A = np.array([[1,2,-3,1], [4,-1,1,2], [2,3,1,-1], [1,-2,3,5]])
b = np.array([5,0,10,3])
for order in [[0,1,2,3], [1,0,3,2], [1,2,0,3]]:
    x, r = jacobi(A[order], b[order], max_iter=500)
    print(order, x)
    plt.semilogy(r, label=str(order))
plt.legend()
plt.xlabel("Шаг")
plt.ylabel("Невязка")
plt.savefig("order.png")
for order in [[1,0,3,2], [1,2,0,3]]:
    for start in [np.zeros(4), np.ones(4), np.random.default_rng(0).normal(size=4)]:
        print("Старт", start)
        jacobi(A[order], b[order], start, max_iter=500)
