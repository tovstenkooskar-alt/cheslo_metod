# Домашние задания: соответствие с примером

В [репозитории-примере](https://github.com/evkkiis/chisl_method) и в этом проекте нумерация не всегда совпадает. Здесь номера в первом столбце относятся к примеру. Исходные задания, их условия и решения оставлены на своих местах. Для отличающихся задач есть отдельные файлы `reference.py`.

| № в примере | Тема | Где смотреть в этом проекте |
| --- | --- | --- |
| [1](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-01/README.md) | Погрешности: три расчёта | [Отдельное решение](homework-01/reference.py). Исходный набор из 16 пунктов оставлен. |
| [2](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-02/README.md) | Устойчивость вычислений | [Основное решение](homework-02/homework.py) и [отдельные случаи](homework-02/reference.py). |
| [3](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-03/README.md) | Погрешности, округление и суммирование | [Основные пункты в нашем ДЗ №1](homework-01/homework.py) и [отдельные случаи](homework-03/reference.py). В примере не показан пункт 9. |
| [4](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-04/README.md) | Массивы NumPy | [Готовое решение в нашем ДЗ №3](homework-03/homework.py). |
| [5](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-05/README.md) | Векторизация и агрегаты | [Отдельное решение](homework-05/reference.py). Исходное профилирование поиска и вычисления квадратов оставлено. Пункт 8 в примере не показан. |
| [6](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-06/README.md) | Половинное деление | [Готовое решение](homework-06/homework.py). |
| [7](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-07/README.md) | Ньютон и секущие | [Основное решение](homework-07/homework.py). [График первой функции](homework-07/reference.py). |
| [8](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-08/README.md) | Метод Гаусса | [Основное решение](homework-08/homework.py) и [дополнительные системы](homework-08/reference.py). |
| [9](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-09/README.md) | Метод Якоби | [Основное решение](homework-09/homework.py) и [график двух критериев сходимости](homework-09/reference.py). |
| [10](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-10/README.md) | Интерполяция | [Готовое решение](homework-10/homework.py). |
| [11](https://github.com/evkkiis/chisl_method/blob/main/HOMEWORKS/homework-11/README.md) | Метод наименьших квадратов | [Готовое решение](homework-11/homework.py). |

В примере для ДЗ №2 не показан пункт 12, в ДЗ №3 последняя задача подписана как №12, хотя в коде указано №13, а в ДЗ №4 дважды указан пункт 2. Повторы не вынесены в отдельные решения.

## Запуск

Выполняй команды из корня проекта. Для расчётов с массивами и построения графиков нужны NumPy и Matplotlib; для некоторых исходных работ также нужен mpmath.

```powershell
python -m pip install numpy matplotlib mpmath
python HOMEWORKS/homework-01/reference.py
python HOMEWORKS/homework-05/reference.py
```

[К главной странице проекта](../README.md)
