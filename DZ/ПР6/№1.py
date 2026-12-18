# Константы пороговых значений для нормального состояния
NORM_TEMP_MIN, NORM_TEMP_MAX = 36.0, 37.0
NORM_PRESS_MIN, NORM_PRESS_MAX = 110, 130
NORM_PULSE_MIN, NORM_PULSE_MAX = 60, 100

# Константы пороговых значений для легкого недомогания (допустимые границы)
MILD_TEMP_MIN, MILD_TEMP_MAX = 35.0, 38.0
MILD_PRESS_MIN, MILD_PRESS_MAX = 105, 140
MILD_PULSE_MIN, MILD_PULSE_MAX = 55, 110


def main():
    try:
        temp = float(input("Введите температуру тела (°C): "))
        pressure = int(input("Введите верхнее давление (мм рт. ст.): "))
        pulse = int(input("Введите пульс (уд/мин): "))
    except ValueError:
        print("Ошибка ввода: необходимо ввести числовые значения.")
        return

    # Проверка на физически невозможные (некорректные) значения
    if not (25.0 <= temp <= 45.0) or not (30 <= pressure <= 300) or not (20 <= pulse <= 250):
        print("Ошибка ввода: введены нереалистичные медицинские показатели.")
        return

    # 1. Проверяем критические отклонения (если хотя бы 1 параметр выходит за рамки допустимого)
    if (
        temp < MILD_TEMP_MIN or temp > MILD_TEMP_MAX
        or pressure < MILD_PRESS_MIN or pressure > MILD_PRESS_MAX
        or pulse < MILD_PULSE_MIN or pulse > MILD_PULSE_MAX
    ):
        status = "Требуется врач"
    # 2. Проверяем, все ли параметры в пределах нормы (используем цепочки сравнений)
    elif (
        NORM_TEMP_MIN <= temp <= NORM_TEMP_MAX
        and NORM_PRESS_MIN <= pressure <= NORM_PRESS_MAX
        and NORM_PULSE_MIN <= pulse <= NORM_PULSE_MAX
    ):
        status = "Нормальное состояние"
    # 3. Все остальные случаи попадают в зону легкого недомогания
    else:
        status = "Легкое недомогание"

    print(f"\nПоказатели: T={temp}°C, Давление={pressure}, Пульс={pulse} уд/мин.")
    print(f"Результат диагностики: {status}")


if __name__ == "__main__":
    main()
