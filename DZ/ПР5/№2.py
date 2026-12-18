def calculate_bmi(weight_kg: float, height_m: float) -> float:
    """Вычисляет Индекс Массы Тела (ИМТ) по весу в кг и росту в метрах."""
    return weight_kg / (height_m ** 2)


def main():
    """Считывает вес и рост пользователя из одной строки и выводит ИМТ."""
    weight, height = map(
        float,
        input("Введите ваш вес (кг) и рост (м) через пробел: ").split()
    )
    
    bmi = calculate_bmi(weight, height)
    print(f"Ваш Индекс Массы Тела (ИМТ): {bmi:.1f}")


if __name__ == "__main__":
    main()
