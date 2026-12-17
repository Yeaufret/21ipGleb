try:
    num1 = int(input("Введите первое целое число: "))
    num2 = int(input("Введите второе целое число: "))
    result = num1 + num2
    print("Сумма чисел:", result)
except ValueError:
    print("Ошибка! Пожалуйста, вводите только целые числа (без букв и точек).")