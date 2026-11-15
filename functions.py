"""Функции обработки двумерного массива. Вариант 7: функции 3, 5, 6, 22, 15."""


def negative_indices(matrix):
    """Функция 3. Возвращает индексы (строка, столбец) отрицательных элементов."""
    return [
        (i, j)
        for i, row in enumerate(matrix)
        for j, value in enumerate(row)
        if value < 0
    ]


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


def rows_and_cols_sums(matrix):
    """Функция 6. Возвращает суммы элементов каждой строки и каждого столбца."""
    row_sums = [sum(row) for row in matrix]
    col_sums = [sum(column) for column in zip(*matrix)]
    return row_sums, col_sums


def sum_even(matrix):
    """Функция 22. Возвращает сумму всех чётных элементов массива."""
    return sum(value for row in matrix for value in row if value % 2 == 0)


def subtract_last_row(matrix):
    """Функция 15. Поэлементно вычитает последнюю строку из всех строк,
    кроме последней. Возвращает новый массив, исходный не изменяется.
    """
    last_row = matrix[-1]
    result = [
        [value - last for value, last in zip(row, last_row)]
        for row in matrix[:-1]
    ]
    result.append(list(last_row))
    return result
