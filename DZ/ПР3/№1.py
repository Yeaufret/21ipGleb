# 1. Список (изменяемый тип)
my_list = [1, 2, 3]
print("Исходный список:", my_list)
my_list[0] = 100
print("Измененный список:", my_list)

# 2. Кортеж (неизменяемый тип)
my_tuple = (1, 2, 3)
print("Исходный кортеж:", my_tuple)
# my_tuple[0] = 100  # Вызовет TypeError: 'tuple' object does not support item assignment

# 3. Строка (неизменяемый тип)
my_string = "cat"
print("Исходная строка:", my_string)
# my_string[0] = 'b'  # Вызовет TypeError: 'str' object does not support item assignment
