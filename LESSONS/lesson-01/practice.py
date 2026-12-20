for step in [0.1, 0.5, 0.01]:
    x = 0
    k = 0
    while abs(x-3) > 1e-6:
        x -= step*2*(x-3)
        k += 1
        if k <= 10:
            print(k, x)
    print("Шаг, число итераций, x", step, k, x)

# Минимальная температура 1–4 января 1981 года
t = [20.7, 17.9, 18.8, 14.6]
forecast = sum(t[:3])/3
print("Прогноз, факт, ошибка", forecast, t[3], abs(forecast-t[3]))
