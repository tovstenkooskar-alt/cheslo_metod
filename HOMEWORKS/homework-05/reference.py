"""Compare Python loops and NumPy on the eight demonstrations in the reference."""
from argparse import ArgumentParser
from math import sin, sqrt
from statistics import median
from time import perf_counter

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
    matrix = rng.normal(size=(args.size // 10, 10))
    cases = [
        (1, "Sum", vector, total, np.sum),
        (2, "Mean and standard deviation", vector, describe, lambda x: (x.mean(), x.std())),
        (3, "Sine squared", vector, lambda x: np.array([sin(v)**2 for v in x]), lambda x: np.square(np.sin(x))),
        (4, "Clip to [0, 1]", vector, lambda x: np.array([max(0.0, min(1.0, v)) for v in x]), lambda x: np.clip(x, 0, 1)),
        (5, "Row sums", matrix, lambda x: np.array([total(row) for row in x]), lambda x: x.sum(axis=1)),
        (6, "Center columns", matrix, center_columns, lambda x: x - x.mean(axis=0)),
        (7, "Maximum and first index", vector, maximum, lambda x: (x.max(), x.argmax())),
        (9, "Absolute values in place", vector, absolute_inplace, lambda x: np.abs(x, out=x)),
    ]
    print(f"{'Task':34} {'Loop, ms':>10} {'NumPy, ms':>10} {'Ratio':>9}")
    for number, name, data, simple, vectorized in cases:
        expected, t_loop = measure(simple, data, args.repeat, mutate=number == 9)
        actual, t_numpy = measure(vectorized, data, args.repeat, mutate=number == 9)
        np.testing.assert_allclose(actual, expected, rtol=1e-10, atol=1e-10)
        if number == 7:
            assert actual[1] == expected[1]
        print(f"{str(number) + '. ' + name:34} {t_loop * 1000:10.3f} {t_numpy * 1000:10.3f} {t_loop / t_numpy:8.2f}x")
    print("Task 8 is not shown in the reference README.")


if __name__ == "__main__":
    main()
