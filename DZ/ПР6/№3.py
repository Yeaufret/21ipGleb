MIN_COORD = 1
MAX_COORD = 8


def main():
    try:
        col1, row1, col2, row2 = map(
            int,
            input("Введите 4 числа от 1 до 8 (столбец и строка для 1-й и 2-й клетки): ").split()
        )
    except ValueError:
        print("Ошибка ввода: введите ровно 4 целых числа через пробел.")
        return

    # Проверка, что все координаты лежат в пределах доски 8x8
    if not (
        MIN_COORD <= col1 <= MAX_COORD
        and MIN_COORD <= row1 <= MAX_COORD
        and MIN_COORD <= col2 <= MAX_COORD
        and MIN_COORD <= row2 <= MAX_COORD
    ):
        print("Ошибка ввода: координаты должны быть в диапазоне от 1 до 8.")
        return

    # Клетки одного цвета, если четность суммы их координат совпадает
    if (col1 + row1) % 2 == (col2 + row2) % 2:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()