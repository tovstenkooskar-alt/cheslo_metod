"""Погрешности, округление и суммирование: ДЗ №3."""

import itertools
import math
from decimal import Decimal


def naive_sum(values):
    total = 0.0
    for value in values:
        total += value
    return total


def relative_error(approx, exact):
    return abs(approx - exact) / abs(exact) if exact else math.inf


def rank_approximations():
    data = (
        ("3.14 ≈ π", 3.14, math.pi),
        ("2.718 ≈ e", 2.718, math.e),
        ("9.8 ≈ 9.81", 9.8, 9.81),
        ("0.333 ≈ 1/3", 0.333, 1 / 3),
    )
    errors = []
    for name, estimate, exact in data:
        absolute = abs(estimate - exact)
        errors.append((name, absolute, absolute / abs(exact) * 100))
    for label, index in (("абсолютной", 1), ("относительной", 2)):
        print(f"По {label} погрешности, от меньшей:")
        for name, absolute, relative in sorted(errors, key=lambda row: row[index]):
            print(f"{name:<16} Δ={absolute:.8g}  δ={relative:.8g}%")


def show_remaining_error_cases():
    print("\n2. Сравнение измерений моста и болта")
    for title, measured, exact, unit in (
        ("мост", 1247, 1250, "м"),
        ("болт", 9.7, 10.0, "мм"),
    ):
        delta = abs(measured - exact)
        print(f"{title}: Δ={delta:g} {unit}, δ={100 * delta / abs(exact):g}%")

    print("\n3. Относительная погрешность как доля")
    for estimate, truth in ((3.14, math.pi), (2.718, math.e), (9.8, 9.81), (0.333, 1/3), (5, 0)):
        ratio = relative_error(estimate, truth)
        print(f"{estimate:g} и {truth:.8g}: {ratio:.8g}")

    print("\n4. Границы истинного значения")
    estimate, bound = 47.3, 0.001
    print(f"[{estimate / (1 + bound):.8f}, {estimate / (1 - bound):.8f}]")

    print("\n5. Граница точности датчиков")
    print(f"Датчик с относительной ошибкой точнее при |T| < {0.3 / 0.005:g} °C")

    print("\n6. Значащие цифры без неоднозначных конечных нулей")
    for raw in ("0.004520", "1200", "1.200", "10.03", "0.03050", "250000"):
        decimal = Decimal(raw)
        if "." not in raw:
            decimal = decimal.normalize()
        print(f"{raw}: {len(decimal.as_tuple().digits)} цифр, {decimal:E}")

    print("\n7. Округление показания до разряда погрешности")
    print(f"{round(4.738291, 2):.2f} ± 0.02")

    print("\n8. Округление к чётному")
    for value in (0.5, 1.5, 2.5, 3.5, -0.5, -1.5, -2.5):
        print(f"{value:g} -> {round(value)}")
    count = 10**6
    half_values = (0.5, 1.5)
    print("Сдвиг вверх:", count / 2)
    print("Сдвиг к чётному на сбалансированной выборке:",
          (count / 2) * sum(round(v) - v for v in half_values))

    print("\n10. Сравнение двоичных приближений")
    value = 0.1 + 0.2
    delta = abs(value - 0.3)
    print(repr(value), value == 0.3, math.isclose(value, 0.3), delta, 100 * delta / 0.3)

    print("\n11. Потеря точности при вычитании")
    print(f"(1 + 10⁻¹⁵) − 1 = {(1 + 1e-15) - 1:.16g}")
    print("Относительная ошибка, %:", 100 * relative_error((1 + 1e-15) - 1, 1e-15))
    b = 10**8
    radical = math.sqrt(b*b - 4)
    print(f"Малый по модулю корень: напрямую {(radical - b) / 2:.16g}, устойчиво {-2 / (b + radical):.16g}")


def main():
    print("1. Два порядка сравнения")
    rank_approximations()
    show_remaining_error_cases()

    methods = (naive_sum, sum, math.fsum)
    count = 10**6
    print("\n12. Контроль: миллион единиц")
    for method in methods:
        total = method(itertools.repeat(1.0, count))
        print(f"{method.__name__}: {total:g}, Δ={abs(total - count):g}, δ={100 * relative_error(total, count):g}%")
        assert total == count

    print("\n13. Малые и большие слагаемые")
    half = count // 2
    def series(first, second):
        return itertools.chain(itertools.repeat(first, half), itertools.repeat(second, half))

    exact = math.fsum(series(1e-10, 1e6))
    for label, first, second in (
        ("малые сначала", 1e-10, 1e6),
        ("большие сначала", 1e6, 1e-10),
    ):
        for method in methods:
            total = method(series(first, second))
            print(f"{label:16} {method.__name__:10} {total:.17g} Δ={abs(total - exact):.8g}")
    print("Встроенный sum зависит от версии Python; наивный цикл показывает эффект порядка.")


if __name__ == "__main__":
    main()
