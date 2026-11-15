"""Функции обработки двумерного массива. Вариант 7: функции 3, 5, 6, 22, 15."""


def multiples_of_five(matrix):
    """Функция 5. Возвращает элементы, кратные 5, вместе с их индексами.

    Результат - список кортежей (строка, столбец, значение).
    """
    return [
        (i, j, value)
        for i, row in enumerate(matrix)
        for j, value in enumerate(row)
        if value % 5 == 0
    ]
