"""Набор из примера: три задачи на погрешности."""

from decimal import Decimal, localcontext


def guaranteed_digits(value, error, places):
    """Число верных значащих цифр по правилу половины разряда."""
    if value <= 0 or error < 0:
        raise ValueError("Ожидаются положительное число и неотрицательная погрешность")
    leading_place = value.adjusted()
    return sum(
        error <= Decimal("0.5").scaleb(leading_place - offset)
        for offset in range(leading_place + places + 1)
    )


def main():
    with localcontext() as ctx:
        ctx.prec = 32
        a, da = Decimal("81.359"), Decimal("0.04")
        count = guaranteed_digits(a, da, places=3)
        print(f"1. Верных цифр: {count}; первые {count} цифры: "
              f"{''.join(str(d) for d in a.as_tuple().digits[:count])}")

        x, y = Decimal("35.49"), Decimal("1.27")
        margin = Decimal("0.002") + Decimal("0.003")
        print(f"2. Сумма: {x + y} ± {margin}")
        print(f"   Разность: {x - y} ± {margin}")

        exact = Decimal(2) * (2 * Decimal(2).sqrt() - 1) / 3
        error = abs(exact - Decimal("1.2188"))
        relative = 100 * error / abs(exact)
        print(f"3. Эталон: {exact:.9f}; абсолютная: {error:.9f}; "
              f"относительная: {relative:.6f} %")


if __name__ == "__main__":
    main()
