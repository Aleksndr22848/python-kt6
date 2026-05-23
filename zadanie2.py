print("="*50)
print("ЗАДАНИЕ 2: filter и map с lambda")
print("="*50)
nums = [-5, 0, 3, 7, -2, 9, 1, -8]
result = list(map(lambda x: x ** 2, filter(lambda x: x > 0, nums)))
print(f"Исходный список: {nums}")
print(f"Результат (положительные числа в квадрате): {result}")