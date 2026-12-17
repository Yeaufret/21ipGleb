# 1. Список (изменяемый)
my_list = [1, 2, 3]
print("Исходный список:", my_list)
my_list[0] = 100
print("Измененный список:", my_list)

print("-" * 30)

# 2. Кортеж (неизменяемый)
my_tuple = (1, 2, 3)
print("Исходный кортеж:", my_tuple)
try:
    my_tuple[0] = 100
except TypeError as e:
    print("Ошибка при изменении кортежа (TypeError):", e)

print("-" * 30)

# 3. Строка (неизменяемая)
my_string = "cat"
print("Исходная строка:", my_string)
try:
    my_string[0] = 'b'
except TypeError as e:
    print("Ошибка при изменении строки (TypeError):", e)