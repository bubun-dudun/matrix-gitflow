"""Практическая работа №4 «Работа с ветками в Git». Вариант 7.

Консольная программа для работы с двумерным массивом целых чисел.
Функции варианта (приложение А): 3, 5, 6, 22, 15.
"""

from functions import (
    multiples_of_five,
    negative_indices,
    rows_and_cols_sums,
    subtract_last_row,
    sum_even,
)
from matrix import create_auto, create_manual, print_matrix, read_int

MENU = """
========== ГЛАВНОЕ МЕНЮ ==========
1. Ввод размера массива
2. Создание массива
3. Просмотр массива
4. Выполнение функций
5. Выход"""


def input_size(state):
    """Пункт 1. Ввод размера массива."""
    print("\n--- Ввод размера массива ---")
    state["cols"] = read_int("Количество элементов по ширине (столбцов): ", 1)
    state["rows"] = read_int("Количество элементов по высоте (строк): ", 1)
    state["matrix"] = None
    print(f"Задан размер массива: {state['rows']} x {state['cols']} (строк x столбцов).")


def create_array(state):
    """Пункт 2. Создание массива: вручную, автоматически, назад."""
    if state["rows"] is None:
        print("Сначала задайте размер массива (пункт 1).")
        return
    while True:
        print("\n--- Создание массива ---")
        print("1. Вручную")
        print("2. Автоматически")
        print("3. Назад")
        choice = input("Выберите пункт: ").strip()
        if choice == "1":
            state["matrix"] = create_manual(state["rows"], state["cols"])
            print("Массив создан.")
            return
        if choice == "2":
            state["matrix"] = create_auto(state["rows"], state["cols"])
            print("Массив заполнен случайными числами от 0 до 100.")
            return
        if choice == "3":
            return
        print("Ошибка: нет такого пункта. Введите 1, 2 или 3.")


def view_array(state):
    """Пункт 3. Просмотр созданного массива."""
    print("\n--- Просмотр массива ---")
    if state["matrix"] is None:
        print("Массив ещё не создан (пункт 2).")
        return
    print(f"Размер: {state['rows']} x {state['cols']}")
    print_matrix(state["matrix"])


def show_negative_indices(matrix):
    """Функция 3: вывод индексов отрицательных элементов."""
    indices = negative_indices(matrix)
    if indices:
        print("Индексы отрицательных элементов [строка][столбец]:")
        print("  " + ", ".join(f"[{i}][{j}]" for i, j in indices))
    else:
        print("Отрицательных элементов в массиве нет.")


def show_multiples_of_five(matrix):
    """Функция 5: вывод элементов, кратных 5, и их индексов."""
    items = multiples_of_five(matrix)
    if items:
        print("Элементы, кратные 5, и их индексы:")
        for i, j, value in items:
            print(f"  [{i}][{j}] = {value}")
    else:
        print("Элементов, кратных 5, в массиве нет.")


def show_rows_and_cols_sums(matrix):
    """Функция 6: вывод сумм строк и столбцов."""
    row_sums, col_sums = rows_and_cols_sums(matrix)
    print("Суммы элементов строк:")
    for i, total in enumerate(row_sums):
        print(f"  строка {i}: {total}")
    print("Суммы элементов столбцов:")
    for j, total in enumerate(col_sums):
        print(f"  столбец {j}: {total}")


def show_sum_even(matrix):
    """Функция 22: вывод суммы чётных элементов."""
    print(f"Сумма всех чётных элементов массива: {sum_even(matrix)}")


def show_subtract_last_row(matrix):
    """Функция 15: вычитание последней строки из остальных."""
    print("Исходный массив:")
    print_matrix(matrix)
    if len(matrix) < 2:
        print("В массиве одна строка - вычитать не из чего, массив не меняется.")
        return
    print("Результат (из каждой строки, кроме последней, вычтена последняя):")
    print_matrix(subtract_last_row(matrix))


FUNCTION_ITEMS = (
    ("а", "Индексы отрицательных элементов массива (функция 3)", show_negative_indices),
    ("б", "Элементы массива, кратные 5, и их индексы (функция 5)", show_multiples_of_five),
    ("в", "Сумма элементов каждого столбца и каждой строки (функция 6)", show_rows_and_cols_sums),
    ("г", "Сумма всех чётных элементов массива (функция 22)", show_sum_even),
    ("д", "Вычесть последнюю строку из всех строк, кроме последней (функция 15)", show_subtract_last_row),
)

# Чтобы пункты можно было выбрать и в английской раскладке.
LATIN_TO_CYRILLIC = {"a": "а", "b": "б", "v": "в", "g": "г", "d": "д", "e": "е"}


def wait_back():
    """Показывает пункт «Назад» и ждёт, пока пользователь его выберет."""
    while True:
        print("\n0. Назад")
        if input("Выберите пункт: ").strip() == "0":
            return
        print("Ошибка: для возврата введите 0.")


def functions_menu(state):
    """Пункт 4. Выполнение функций (пункты а-е)."""
    if state["matrix"] is None:
        print("Сначала создайте массив (пункт 2).")
        return
    while True:
        print("\n--- Выполнение функций ---")
        for letter, description, _ in FUNCTION_ITEMS:
            print(f"{letter}) {description}")
        print("е) Назад")
        choice = input("Выберите пункт (а-е): ").strip().lower()
        choice = LATIN_TO_CYRILLIC.get(choice, choice)
        if choice == "е":
            return
        for letter, _, handler in FUNCTION_ITEMS:
            if choice == letter:
                print()
                handler(state["matrix"])
                wait_back()
                break
        else:
            print("Ошибка: нет такого пункта. Введите букву от а до е.")


def main():
    """Главный цикл программы."""
    state = {"rows": None, "cols": None, "matrix": None}
    while True:
        print(MENU)
        choice = input("Выберите пункт меню: ").strip()
        if choice == "1":
            input_size(state)
        elif choice == "2":
            create_array(state)
        elif choice == "3":
            view_array(state)
        elif choice == "4":
            functions_menu(state)
        elif choice == "5":
            print("Программа завершена.")
            break
        else:
            print("Ошибка: нет такого пункта меню. Введите число от 1 до 5.")


if __name__ == "__main__":
    main()
