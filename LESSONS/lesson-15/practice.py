import numpy as np
import matplotlib.pyplot as plt


def trapezoid(y,h):
    return h*(sum(y[1:-1])+(y[0]+y[-1])/2)


print("Шаг, левые, правые, средние, трапеции")
for name,f,exact in [("x",lambda x:x,2), ("x²",lambda x:x*x,8/3), ("exp",np.exp,np.exp(2)-1)]:
    for h in [0.1,0.05]:
        x = np.linspace(0,2,round(2/h)+1)
        y = f(x)
        s = np.array([h*sum(y[:-1]), h*sum(y[1:]), h*sum(f(x[:-1]+h/2)), trapezoid(y,h)])
        err = abs(s-exact)
        print(name,h,s,"Ошибки",err)
        if h == 0.05:
            print("Отношение", [a/b if b > 1e-14 else "-" for a,b in zip(prev,err)])
        prev = err

rng = np.random.default_rng(7)
t = np.arange(0,10.1,0.5)
v = 3+2*np.sin(np.pi*t/5)
plt.plot(t,v,label="Точная")
for sigma in [0,0.2,1]:
    y = v if sigma == 0 else v+rng.normal(0,sigma,len(t))
    s = trapezoid(y,0.5)
    print("Шум, путь, ошибка, оценка",sigma,s,abs(s-30),sigma*np.sqrt(20)*0.5)
    if sigma:
        smooth = np.convolve(np.pad(y,1,mode="edge"),np.ones(3)/3,mode="valid")
        print("После сглаживания",trapezoid(smooth,0.5))
        print("Время и скорость",np.column_stack((t,y)))
        plt.plot(t,y,".-",label=f"Шум {sigma}")
        plt.plot(t,smooth,"--",label=f"Среднее {sigma}")
plt.legend()
plt.xlabel("Время")
plt.ylabel("Скорость")
plt.savefig("speed.png")
plt.close()

t = np.arange(0,25,2)
p = np.array([2,1.8,1.6,1.7,2.4,3.5,4.6,4.9,4.4,3.8,3.1,2.5,2.1])
print("Левые, правые, трапеции",2*sum(p[:-1]),2*sum(p[1:]),trapezoid(p,2))
print("Рост мощности",np.diff(p)/2)
print("Пик",t[p.argmax()])
plt.step(t,p,where="post",label="Левые")
plt.step(t,p,where="pre",label="Правые")
plt.plot(t,p,"o-",label="Трапеции")
plt.fill_between(t,p,alpha=0.1)
plt.legend()
plt.xlabel("Час")
plt.ylabel("кВт")
plt.savefig("power.png")
