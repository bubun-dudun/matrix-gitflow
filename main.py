"""Практическая работа №4 «Работа с ветками в Git». Вариант 7.

Консольная программа для работы с двумерным массивом целых чисел.
Функции варианта (приложение А): 3, 5, 6, 22, 15.
"""

MENU = """
========== ГЛАВНОЕ МЕНЮ ==========
1. Ввод размера массива
2. Создание массива
3. Просмотр массива
4. Выполнение функций
5. Выход"""


def input_size(state):
    """Пункт 1. Ввод размера массива."""
    print("Пункт в разработке.")


def create_array(state):
    """Пункт 2. Создание массива: вручную, автоматически, назад."""
    print("Пункт в разработке.")


def view_array(state):
    """Пункт 3. Просмотр созданного массива."""
    print("Пункт в разработке.")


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
