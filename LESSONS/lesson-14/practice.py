import numpy as np
import matplotlib.pyplot as plt


def diff(y, h):
    right = (y[1:]-y[:-1])/h
    central = (y[2:]-y[:-2])/(2*h)
    second = (y[2:]-2*y[1:-1]+y[:-2])/h**2
    return right, central, second


def mae(a,b):
    return np.mean(abs(a-b))


steps = np.array([0.2,0.1,0.05,0.025])
errors = []
for h in steps:
    t = np.arange(0,np.pi,h)
    d, c, _ = diff(np.sin(t), h)
    v = np.cos(t)
    errors.append([mae(d,v[:-1]), mae(d,v[1:]), mae(c,v[1:-1])])
    print("Шаг, правая, левая, центральная", h, *errors[-1])
print("Уменьшение", np.array(errors[1])/errors[2])
for label, e in zip(["Правая","Левая","Центральная"], np.array(errors).T):
    print(label, "порядок", np.polyfit(np.log(steps),np.log(e),1)[0])
    plt.loglog(steps,e,"o-",label=label)
plt.legend()
plt.xlabel("Шаг")
plt.ylabel("Средняя ошибка")
plt.savefig("steps.png")
plt.close()

h = 0.25
t = np.arange(0,4.01,h)
s = 3*t*t-2*t+5
v = 6*t-2
noise = s+np.random.default_rng(42).normal(0,0.05,len(t))
smooth = np.convolve(noise,np.ones(3)/3,mode="valid")
fig, ax = plt.subplots(3,1,figsize=(9,9))
ax[1].plot(t,v,label="Точная")
ax[2].axhline(6,label="Точное")
for name, y, cut in [("Без шума",s,0), ("Шум",noise,0), ("Среднее",smooth,1)]:
    x = t[cut:len(t)-cut]
    ref = 6*x-2
    d,c,a = diff(y,h)
    print(name, "Правая, левая, центральная, ускорение",
          mae(d,ref[:-1]),mae(d,ref[1:]),mae(c,ref[1:-1]),mae(a,6))
    ax[0].plot(x,y,".-",label=name)
    ax[1].plot(x[1:-1],c,".-",label=name)
    ax[2].plot(x[1:-1],a,".-",label=name)
for plot, label in zip(ax,["Положение","Скорость","Ускорение"]):
    plot.set_ylabel(label)
    plot.legend()
fig.tight_layout()
fig.savefig("motion.png")
plt.close()

t = np.arange(0,24,2)
y = np.array([15.2,14.1,13.5,14.8,17.2,20.5,23.1,24,23.2,20.1,17.5,15.8])
d,c,a = diff(y,2)
print("Час, температура", np.column_stack((t,y)))
print("Час, скорость, ускорение", np.column_stack((t[1:-1],c,a)))
print("Максимум температуры", t[y.argmax()])
print("Рост и спад по центральной", t[1:-1][c.argmax()], t[1:-1][c.argmin()])
print("Смена знака ускорения после", t[1:-2][a[:-1]*a[1:] < 0])
fig, ax = plt.subplots(2,1,figsize=(9,6))
for x,z,name in [(t[:-1],d,"Правая"),(t[1:],d,"Левая"),(t[1:-1],c,"Центральная")]:
    ax[0].plot(x,z,".-",label=name)
ax[0].legend()
ax[0].set_ylabel("°C/ч")
ax[1].plot(t[1:-1],a,"o-")
ax[1].axhline(0,color="black")
ax[1].set(xlabel="Час",ylabel="°C/ч²")
fig.savefig("temperature.png")
