MIN_POCKET = 0
MAX_POCKET = 36


def main():
    try:
        pocket = int(input("Введите номер кармана рулетки (от 0 до 36): "))
    except ValueError:
        print("ошибка ввода")
        return

    # Проверка диапазона с помощью цепочки сравнений и оператора not
    if not (MIN_POCKET <= pocket <= MAX_POCKET):
        print("ошибка ввода")
    elif pocket == 0:
        print("зеленый")
    # Группы диапазонов с одинаковым правилом (нечетные — красные, четные — черные)
    elif (1 <= pocket <= 10) or (19 <= pocket <= 28):
        if pocket % 2 != 0:
            print("красный")
        else:
            print("черный")
    # Оставшиеся диапазоны: 11–18 и 29–36 (нечетные — черные, четные — красные)
    else:
        if pocket % 2 != 0:
            print("черный")
        else:
            print("красный")


if __name__ == "__main__":
    main()
