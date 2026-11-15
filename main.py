"""Практическая работа №4 «Работа с ветками в Git». Вариант 7.

Консольная программа для работы с двумерным массивом целых чисел.
Функции варианта (приложение А): 3, 5, 6, 22, 15.
"""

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


def functions_menu(state):
    """Пункт 4. Выполнение функций."""
    print("Пункт в разработке.")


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
