"""Вспомогательные функции: ввод чисел, создание и вывод массива."""

import random

MIN_VALUE = 0
MAX_VALUE = 100


def read_int(prompt, min_value=None):
    """Запрашивает у пользователя целое число, пока ввод не будет корректным."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue
        if min_value is not None and value < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}.")
            continue
        return value


def create_manual(rows, cols):
    """Ручной ввод: пользователь вводит каждый элемент, видя его индекс."""
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(read_int(f"Элемент [{i}][{j}] = "))
        matrix.append(row)
    return matrix


def create_auto(rows, cols):
    """Автоматическое заполнение случайными целыми числами от 0 до 100."""
    return [
        [random.randint(MIN_VALUE, MAX_VALUE) for _ in range(cols)]
        for _ in range(rows)
    ]


def print_matrix(matrix):
    """Выводит массив на экран с номерами строк и столбцов."""
    cols = len(matrix[0])
    width = max(len(str(value)) for row in matrix for value in row)
    width = max(width, len(str(cols - 1)))
    label = len(str(len(matrix) - 1))
    print(" " * (label + 3) + " ".join(str(j).rjust(width) for j in range(cols)))
    print(" " * (label + 1) + "+" + "-" * ((width + 1) * cols))
    for i, row in enumerate(matrix):
        values = " ".join(str(value).rjust(width) for value in row)
        print(f"{str(i).rjust(label)} | {values}")
