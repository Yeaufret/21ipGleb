name = input("Введите ваше имя: ")
surname = input("Введите вашу фамилию: ")
age = int(input("Введите ваш возраст: "))
gpa = float(input("Введите ваш средний балл: "))
is_budget = input("Вы учитесь на бюджете? (да/нет): ").lower() == "да"

print("\n--- АНКЕТА СТУДЕНТА ---")
print(f"Студент: {surname} {name}")
print(f"Возраст: {age} лет")
print(f"Средний балл: {gpa}")
print(f"Бюджетная форма обучения: {is_budget}")
