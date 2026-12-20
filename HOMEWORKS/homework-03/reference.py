"""Отличия примера ДЗ №3 о погрешностях и суммировании.

В примере №3 — это не NumPy. Исходное ДЗ №1 уже решает задачи №1–8,
10–13 из примера. Здесь отдельно воспроизведены сортировка в №1,
контрольный случай из единиц в №12 и сравнение sum/цикла в №13.
В примере нет №9, а второй заголовок №12 относится к №13.
"""

import itertools
import math


def naive_sum(values):
    total = 0.0
    for value in values:
        total += value
    return total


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


def main():
    print("1. Два порядка сравнения")
    rank_approximations()

    methods = (naive_sum, sum, math.fsum)
    count = 10**6
    print("\n12. Контроль: миллион единиц")
    for method in methods:
        total = method(itertools.repeat(1.0, count))
        print(f"{method.__name__}: {total:g}, ошибка {abs(total - count):g}")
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
