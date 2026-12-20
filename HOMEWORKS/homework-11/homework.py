from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt


def picture(filename):
    folder = Path(__file__).resolve().parent / "img"
    folder.mkdir(exist_ok=True)
    return folder / filename


def least_squares_linear(x, y, w):
    sx = sum(w*x)
    sy = sum(w*y)
    a = (sum(w)*sum(w*x*y)-sx*sy)/(sum(w)*sum(w*x*x)-sx*sx)
    b = (sy-a*sx)/sum(w)
    return a, b


def metrics(y, pred):
    r = y-pred
    return 1-sum(r*r)/sum((y-y.mean())**2), np.sqrt(np.mean(r*r))


def lines(x, y, cases, true, name):
    fig, ax = plt.subplots(1,3,figsize=(14,4))
    t = np.linspace(0,10)
    ax[0].plot(t,true[0]*t+true[1],"k--",label="Истина")
    ax[0].scatter(x[:10],y[:10],label="σ = 0,5")
    ax[0].scatter(x[10:],y[10:],marker="x",label="σ = 3")
    print("Метод, a, b, R², RMSE")
    for i, (title, w) in enumerate(cases,1):
        a,b = least_squares_linear(x,y,w)
        # polyfit взвешивает сами остатки, а не их квадраты.
        check = np.polyfit(x, y, 1, w=np.sqrt(w))
        np.testing.assert_allclose([a, b], check, atol=1e-10)
        print(f"Проверка NumPy ({title}): a={check[0]:.6f}, b={check[1]:.6f}")
        pred = a*x+b
        keep = w > 0
        print(title,a,b,*metrics(y[keep],pred[keep]))
        ax[0].plot(t,a*t+b,label=title)
        ax[i].scatter(x[keep],(y-pred)[keep])
        ax[i].axhline(0,color="black")
        ax[i].set_title("Остатки. "+title)
    ax[0].legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(picture(name+".png"))
    plt.close(fig)


def polys(x,y,n,show):
    t = np.linspace(x.min(),x.max(),300)
    fig, ax = plt.subplots(2,2,figsize=(11,7))
    ax = ax.flat
    ax[0].scatter(x,y)
    print("Степень, коэффициенты, R², RMSE, прогноз при x=4")
    for d in range(1,n+1):
        p = np.poly1d(np.polyfit(x,y,d))
        print(d,p.c,*metrics(y,p(x)),p(4))
        ax[0].plot(t,p(t),label=str(d))
        if d in show:
            a = ax[show.index(d)+1]
            a.scatter(x,y-p(x))
            a.axhline(0,color="black")
            a.set_title(f"Остатки, степень {d}")
    ax[0].legend()
    fig.tight_layout()
    fig.savefig(picture("polys.png"))
    plt.close(fig)

rng = np.random.default_rng(3)
x = rng.uniform(0,10,25)
y = 4*x-1+np.r_[rng.normal(0,0.5,10), rng.normal(0,3,15)]
w = 1/np.r_[np.full(10,0.5),np.full(15,3)]**2
lines(x,y,[("Обычный",np.ones(25)), ("С весами",w)], (4,-1), "weighted")

rng = np.random.default_rng(4)
x = rng.uniform(-3,3,50)
y = x**3-2*x*x+x+5+rng.normal(0,2,50)
polys(x,y,5,[1,3,5])
print("Точное значение при x=4 без шума: 41")

rng = np.random.default_rng(5)
x1,x2 = rng.uniform(0,5,(2,100))
y = 2*x1+3*x2+4+rng.normal(size=100)
X = np.column_stack([np.ones(100),x1,x2])
beta = np.linalg.solve(X.T @ X, X.T @ y)
ref = np.linalg.lstsq(X,y,rcond=None)[0]
print("МНК, NumPy, истина, ошибка")
for b,r,v in zip(beta,ref,[4,2,3]):
    print(b,r,v,abs(b-v))
pred = X @ beta
print("R², RMSE", *metrics(y,pred))
fig, ax = plt.subplots(1,2,figsize=(10,4))
ax[0].scatter(pred,y)
ax[0].plot(pred,pred,color="black")
ax[0].set(xlabel="Прогноз",ylabel="Измерение")
ax[1].scatter(pred,y-pred)
ax[1].axhline(0,color="black")
ax[1].set(xlabel="Прогноз",ylabel="Остаток")
fig.tight_layout()
fig.savefig(picture("regression.png"))
