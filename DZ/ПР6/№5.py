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

    if col1 == col2 and row1 == row2:
        print("Ошибка ввода: клетки должны быть различными.")
        return

    # Ферзь объединяет ходы ладьи (один столбец или одна строка) и слона (диагональ)
    is_rook_move = (col1 == col2) or (row1 == row2)
    is_bishop_move = abs(col1 - col2) == abs(row1 - row2)

    if is_rook_move or is_bishop_move:
        print("YES")
    else:
        print("NO")


if __name__ == "__main__":
    main()
