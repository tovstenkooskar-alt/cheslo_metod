import numpy as np
import matplotlib.pyplot as plt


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
    keep = cases[1][1] > 0
    ax[0].scatter(x[keep],y[keep])
    ax[0].scatter(x[~keep],y[~keep],marker="x",label="выброс")
    print("Метод, a, b, R², RMSE")
    for i, (title, w) in enumerate(cases,1):
        a,b = least_squares_linear(x,y,w)
        assert np.allclose([a,b], np.polyfit(x,y,1,w=np.sqrt(w)))
        pred = a*x+b
        keep = w > 0
        print(title,a,b,*metrics(y[keep],pred[keep]))
        ax[0].plot(t,a*t+b,label=title)
        ax[i].scatter(x[keep],(y-pred)[keep])
        ax[i].axhline(0,color="black")
        ax[i].set_title("Остатки. "+title)
    ax[0].legend()
    fig.savefig(name+".png")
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
    fig.savefig("polys.png")
    plt.close(fig)

rng = np.random.default_rng(0)
x = rng.uniform(0,10,30)
y = 3*x+2+rng.normal(0,1.5,30)
y[14] += 20
lines(x,y,[("С выбросом", np.ones(30)), ("Без выброса", (np.arange(30)!=14).astype(float))], (3,2), "outlier")
rng = np.random.default_rng(1)
x = rng.uniform(-5,5,40)
y = 0.5*x*x+x+3+rng.normal(size=40)
polys(x,y,3,[1,2,3])
