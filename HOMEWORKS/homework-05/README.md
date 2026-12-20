# Время и память

[Условие](https://github.com/yaroslavrychikin-crypto/chisl-metod/blob/main/dz/dz6.md) · [К списку работ](../../README.md)

[hw1_search.py](hw1_search.py) · [Вывод программы](hw1_search.txt)

[hw2_squares.py](hw2_squares.py) · [Вывод программы](hw2_squares.txt)

[Разбор](hw1_analysis.md)

[Разбор](hw2_analysis.md)

| N | list, мкс | set, мкс | dict, мкс | list/set | list/dict |
| --- | --- | --- | --- | --- | --- |
| 100 | 0.7066 | 0.0195 | 0.0205 | 36.236 | 34.468 |
| 1000 | 7.1117 | 0.0195 | 0.0205 | 364.71 | 346.91 |
| 10000 | 71.626 | 0.0195 | 0.0205 | 3673.1 | 3494 |
| 1e+05 | 786.82 | 0.0195 | 0.021 | 40350 | 37468 |

![Время и память](hw1_search.png)

![Время и память](hw2_squares.png)
