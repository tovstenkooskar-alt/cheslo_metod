"""ДЗ №2: обусловленность, устойчивость и постановка эксперимента."""

import math
import random
import sys
from decimal import Decimal
from itertools import repeat

import numpy as np
from mpmath import mp


mp.dps = 60


def heading(number, topic):
    print(f"\n{number}. {topic}")


def percent(value, reference):
    return float(100 * abs(mp.mpf(float(value)) - reference) / abs(reference))


def compare(label, direct, stable, reference):
    print(f"{label:>8}  прямой {percent(direct, reference):.3e}%  "
          f"устойчивый {percent(stable, reference):.3e}%")


def area_series(radius, terms):
    pi_approx = 4 * math.fsum((-1) ** k / (2 * k + 1) for k in range(terms))
    return radius**2 * pi_approx


def naive_sum(values):
    total = 0.0
    for value in values:
        total += value
    return total


def conditioning():
    heading(1, "Числа обусловленности")
    for title, condition in (
        ("sqrt(x)", 0.5),
        ("ln(1.001)", 1 / math.log(1.001)),
        ("x−1 при x=1.000001", abs(1.000001 / (1.000001 - 1))),
        ("sin(π/2)", 0),
    ):
        print(f"{title}: {condition:.8g}")

    heading(2, "Влияние возмущения при вычитании")
    a, b, step = 1 + 1e-8, 1.0, 1e-9
    difference = a - b
    change = (a + step - b) - difference
    predicted = abs(a / difference) * abs(step / a)
    print(f"a−b={difference:.8g}, Δf={change:.8g}")
    print(f"Измеренный сдвиг: {100*abs(change/difference):.5g}%; прогноз: {100*predicted:.5g}%")

    heading(3, "Сдвиг корней (x−1)² = ε")
    for eps in (1e-2, 1e-4, 1e-6):
        shift = math.sqrt(eps)
        print(f"ε={eps:g}  корни {1-shift:g}, {1+shift:g}  сдвиг={shift:g}  сдвиг/ε={shift/eps:g}")

    heading(4, "Грубое приближение π в площади круга")
    exact, approximation = 100 * math.pi, area_series(10, 10)
    print(f"Эталон {exact:.6f}; 10 членов ряда {approximation:.6f}; ошибка {abs(exact-approximation):.6f}")


def stability():
    heading(5, "Малый корень квадратного уравнения")
    for b in (10**4, 10**8, 10**12):
        radical = math.sqrt(b*b - 4)
        compare(str(b), (radical-b)/2, -2/(radical+b), -2/(mp.sqrt(b*b-4)+b))

    heading(6, "Потеря точности в (1−cos x)/x²")
    for p in (2, 4, 6, 8, 10):
        value = 10.0**(-p)
        true_x = mp.mpf(f"1e-{p}")
        compare(f"1e-{p}", (1-math.cos(value))/value**2,
                2*(math.sin(value/2)/value)**2, (1-mp.cos(true_x))/true_x**2)

    heading(7, "Разность корней")
    for x in (1e4, 1e8, 1e12, 1e14, 1e16):
        denominator = math.sqrt(x+1) + math.sqrt(x)
        reference = 1 / (mp.sqrt(mp.mpf(x)+1) + mp.sqrt(x))
        compare(f"{x:g}", math.sqrt(x+1)-math.sqrt(x), 1/denominator, reference)

    heading(8, "log(1+x) и log1p(x)")
    for p in (2, 8, 12, 16):
        x = 10.0**(-p)
        compare(f"1e-{p}", math.log(1+x), math.log1p(x), mp.log1p(mp.mpf(f"1e-{p}")))
    x = 1e-16
    print(f"expm1: {math.exp(x)-1:g} против {math.expm1(x):g}; hypot(1e308, 1e308)={math.hypot(1e308,1e308):.8g}")

    heading(9, "Погрешность гармонической суммы")
    for n in (10**5, 10**6, 10**7):
        values = 1 / np.arange(1, n+1, dtype=np.float64)
        reference = mp.harmonic(n)
        errors = [percent(operation(map(float, values)), reference)
                  for operation in (naive_sum, sum, math.fsum)]
        print(f"n={n}: цикл {errors[0]:.3e}%, sum {errors[1]:.3e}%, fsum {errors[2]:.3e}%")


def one_dtype(value, dtype):
    x = dtype(value)
    denominator = x * x
    direct = (dtype(1) - np.cos(x)) / denominator
    half_sine = np.sin(x / dtype(2))
    stable = dtype(2) * (half_sine * half_sine) / denominator
    x_exact = mp.mpf(value)
    return direct, stable, (1 - mp.cos(x_exact)) / x_exact**2


def experiments():
    heading(10, "Влияние аргумента, типа и формулы")
    for value in ("0.01", "0.0001", "0.000001", "0.00000001"):
        direct, _, reference = one_dtype(value, np.float64)
        print(f"x={value}: {percent(direct, reference):.3e}%")
    for number_type in (np.float32, np.float64):
        compare(number_type.__name__, *one_dtype("0.000001", number_type))

    heading(11, "Две оценки площади и эталон")
    actual = 100 * math.pi
    series = area_series(10, 5)
    rounded = 100 * float(Decimal("3.14159"))
    for label, estimate in (("5 членов ряда", series), ("π ≈ 3.14159", rounded)):
        print(f"{label}: {estimate:.8f}; ошибка {abs(estimate-actual):.8f}")
    print(f"Относительные ошибки: {percent(series, 100*mp.pi):.6g}% и "
          f"{percent(rounded, 100*mp.pi):.6g}%")
    print(f"Оценки равны: {series == rounded}; эталон {actual:.8f}")

    heading(13, "Повторяемость случайной выборки")
    print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}")

    def trial(seed):
        source = random.Random(seed)
        py_values = [source.random() for _ in range(10**5)]
        np_values = np.random.default_rng(seed).random(10**5).tolist()
        return tuple((sum(values), math.fsum(values), float(np.sum(values)))
                     for values in (py_values, np_values))

    a, b, c = (trial(seed) for seed in (42, 42, 43))
    for label, result in (("42 (первый)", a), ("42 (повтор)", b), ("43", c)):
        print(f"seed {label}: random {result[0]}, NumPy {result[1]}")
    print(f"Повтор совпал: {a == b}; смена seed меняет результат: {a != c}")
    assert a == b and a != c

    heading(14, "Большие, субнормальные значения и бесконечности")
    for value in (1e300, 1e-300, 0.0, math.ulp(0.0), math.inf, math.nan):
        print(f"{value:g}: цикл={naive_sum(repeat(value, 10)):g}; sum={sum(repeat(value, 10)):g}; fsum={math.fsum(repeat(value, 10)):g}")
    opposite = (math.inf, -math.inf)
    try:
        combined = math.fsum(opposite)
    except ValueError:
        combined = "ValueError"
    print(f"+inf и −inf: sum={sum(opposite)}; fsum={combined}")


def main():
    conditioning()
    stability()
    experiments()


if __name__ == "__main__":
    main()
