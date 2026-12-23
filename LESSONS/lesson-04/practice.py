"""Практика 4. Сравнение циклов и операций над массивами."""
from argparse import ArgumentParser
from math import sin, sqrt
from time import perf_counter
from statistics import median

import numpy as np


def total(values):
    result = 0.0
    for value in values:
        result += float(value)
    return result


def describe(values):
    mean = total(values) / len(values)
    variance = 0.0
    for value in values:
        variance += (float(value) - mean) ** 2
    return mean, sqrt(variance / len(values))


def center_columns(matrix):
    means = [total(column) / len(matrix) for column in matrix.T]
    return np.array([[float(value) - mean for value, mean in zip(row, means)]
                     for row in matrix])


def maximum(values):
    position = 0
    for i, current in enumerate(values):
        if current > values[position]:
            position = i
    return float(values[position]), position


def absolute_inplace(values):
    for i, value in enumerate(values):
        values[i] = abs(value)
    return values


def masked_absolute(values):
    values[values < 0] *= -1
    return values


def measure(operation, source, repeat, mutate=False):
    elapsed = []
    for _ in range(repeat):
        data = source.copy() if mutate else source
        start = perf_counter()
        result = operation(data)
        elapsed.append(perf_counter() - start)
    return result, median(elapsed)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--size", type=int, default=1_000_000)
    parser.add_argument("--repeat", type=int, default=3)
    args = parser.parse_args()
    if args.size < 10 or args.repeat < 1:
        parser.error("--size must be at least 10 and --repeat must be positive")

    rng = np.random.default_rng(42)
    vector = rng.normal(size=args.size)
    matrix = vector[:args.size // 10 * 10].reshape(-1, 10)
    cases = [
        (1, "Сумма", vector, total, np.sum),
        (2, "Среднее и σ", vector, describe, lambda x: (x.mean(), x.std())),
        (3, "sin(x) + x²", vector, lambda x: np.array([sin(v) + v*v for v in x]), lambda x: np.sin(x) + x**2),
        (4, "Ограничение до [0, 1]", vector, lambda x: np.array([max(0.0, min(1.0, v)) for v in x]), lambda x: np.clip(x, 0, 1)),
        (5, "Суммы строк", matrix, lambda x: np.array([total(row) for row in x]), lambda x: x.sum(axis=1)),
        (6, "Центрирование столбцов", matrix, center_columns, lambda x: x - x.mean(axis=0)),
        (7, "Максимум и первый индекс", vector, maximum, lambda x: (x.max(), x.argmax())),
        (9, "Модуль на месте", vector, absolute_inplace, masked_absolute),
    ]
    print(f"{'Задача':34} {'Цикл, мс':>10} {'NumPy, мс':>10} {'Ускорение':>9}")
    for number, name, data, simple, vectorized in cases:
        expected, t_loop = measure(simple, data, args.repeat, mutate=number == 9)
        actual, t_numpy = measure(vectorized, data, args.repeat, mutate=number == 9)
        np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=1e-10)
        if number == 7:
            assert actual[1] == expected[1]
        print(f"{str(number) + '. ' + name:34} {t_loop * 1000:10.3f} {t_numpy * 1000:10.3f} {t_loop / t_numpy:8.2f}x")
        if number == 1:
            print(f"   Сумма = {actual:.8f}")
        elif number == 2:
            np.testing.assert_allclose(actual, expected, rtol=0, atol=1e-12)
            print(f"   Среднее = {actual[0]:.10f}, σ = {actual[1]:.10f}")
        elif number == 4:
            print(f"   Заменено элементов = {np.count_nonzero(actual != data)}")
        elif number == 6:
            print(f"   Наибольшее |среднее| = {np.max(np.abs(actual.mean(axis=0))):.3g}")
        elif number == 7:
            print(f"   Максимум = {actual[0]:.8f}, индекс = {actual[1]}")
        else:
            print("   Начало массива", np.round(actual[:3], 6))
    print("Все результаты цикла и NumPy совпали в пределах допуска.")


if __name__ == "__main__":
    main()
