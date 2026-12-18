MIN_COORD = 1
MAX_COORD = 8


def main():
    try:
        col1, row1, col2, row2 = map(
            int,
            input("Введите 4 числа от 1 до 8 (координаты двух различных клеток): ").split()
        )
    except ValueError:
        print("Ошибка ввода: введите ровно 4 целых числа через пробел.")
        return

    if not (
        MIN_COORD <= col1 <= MAX_COORD
        and MIN_COORD <= row1 <= MAX_COORD
        and MIN_COORD <= col2 <= MAX_COORD
        and MIN_COORD <= row2 <= MAX_COORD
    ):
        print("Ошибка ввода: координаты должны быть от 1 до 8.")
        return

    # Проверка, что клетки действительно различны
    if col1 == col2 and row1 == row2:
        print("Ошибка ввода: клетки должны быть различными.")
        return

    # Слон ходит по диагонали: смещение по горизонтали должно равняться смещению по вертикали
    if abs(col1 - col2) == abs(row1 - row2):
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
