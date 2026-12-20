"""Дополнительные случаи из примера ДЗ №2.

Исходный homework.py покрывает №1–3, 5–9, 13 и основной смысл
№10, 11, 14. Здесь проверяются отличающиеся входные данные.
В примере после №11 сразу идёт №13; исходное задание №12 оставлено.
"""

import math
import struct
from decimal import Decimal, localcontext


def area_with_pi(radius, terms):
    pi_approx = 4 * math.fsum(
        (1 if k % 2 == 0 else -1) / (2 * k + 1) for k in range(terms)
    )
    return radius**2 * pi_approx


def as_float32(value):
    return struct.unpack("!f", struct.pack("!f", value))[0]


def exact_cosine_ratio(x):
    # Ряд для (1 - cos(x)) / x**2 без вычитания близких чисел.
    with localcontext() as ctx:
        ctx.prec = 65
        square = Decimal(x) ** 2
        term = total = Decimal("0.5")
        for n in range(1, 24):
            term *= -square / ((2 * n + 1) * (2 * n + 2))
            total += term
        return +total


def cosine_ratios(x, cast):
    value = cast(float(x))
    denominator = cast(value * value)
    direct = cast(cast(1 - cast(math.cos(value))) / denominator)
    half_sine = cast(math.sin(cast(value / 2)))
    stable = cast(cast(2 * cast(half_sine**2)) / denominator)
    return direct, stable


def percentage(value, exact):
    with localcontext() as ctx:
        ctx.prec = 60
        return abs(Decimal.from_float(value) - exact) / abs(exact) * 100


def safe_fsum(values):
    try:
        return math.fsum(values)
    except ValueError:
        return "ValueError"


def main():
    print("3. Отношение сдвига корня к возмущению")
    for eps in (1e-2, 1e-4, 1e-6):
        shift = math.sqrt(eps)
        print(f"eps={eps:g}\tсдвиг={shift:g}\tсдвиг/eps={shift/eps:g}")

    radius = 10
    true_area = math.pi * radius**2
    approximate = area_with_pi(radius, 10)
    print("\n4. Площадь круга: эталон, приближение, ошибка")
    print(true_area, approximate, abs(approximate - true_area))
    assert abs(true_area - approximate) > 0

    print("\n10. Ошибка прямой формулы при разных x, %")
    for x in ("0.01", "0.0001", "0.000001", "0.00000001"):
        direct, _ = cosine_ratios(x, float)
        print(f"x={x}\t{percentage(direct, exact_cosine_ratio(x)):.3g}")

    x = "0.000001"
    exact = exact_cosine_ratio(x)
    print("x=1e-6, тип\tпрямой способ, %\tчерез синус, %")
    for name, cast in (("float32", as_float32), ("float64", float)):
        direct, stable = cosine_ratios(x, cast)
        print(f"{name}\t{percentage(direct, exact):.3g}\t{percentage(stable, exact):.3g}")
        assert percentage(stable, exact) < percentage(direct, exact)

    first = area_with_pi(radius, 5)
    second = 3.14159 * radius**2
    print("\n11. Две оценки площади и независимый эталон")
    for label, value in (("5 членов ряда", first), ("π ≈ 3.14159", second)):
        print(f"{label}: {value:.8f}; ошибка {abs(value - true_area):.8f}")
    print("Оценки равны:", first == second)

    print("\n14. Специальные значения, sum и fsum")
    for value in (1e300, 1e-300, 0.0, math.ulp(0.0), math.inf, math.nan):
        values = (value,) * 10
        print(value, sum(values), safe_fsum(values))
    mixed = (math.inf, -math.inf)
    print("+inf и -inf:", sum(mixed), safe_fsum(mixed))
    assert math.isnan(sum(mixed)) and safe_fsum(mixed) == "ValueError"


if __name__ == "__main__":
    main()
