"""Вспомогательные функции: ввод чисел, создание и вывод массива."""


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
