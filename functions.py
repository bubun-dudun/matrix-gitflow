"""Функции обработки двумерного массива. Вариант 7: функции 3, 5, 6, 22, 15."""


def negative_indices(matrix):
    """Функция 3. Возвращает индексы (строка, столбец) отрицательных элементов."""
    return [
        (i, j)
        for i, row in enumerate(matrix)
        for j, value in enumerate(row)
        if value < 0
    ]
