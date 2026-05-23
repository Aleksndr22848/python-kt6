print("="*50)
print("ЗАДАНИЕ 3")
print("="*50)
def transform_list(data, func):
    """
    Применяет функцию func к каждому элементу списка data
    Возвращает новый список
    """
    return [func(item) for item in data]
result1 = transform_list(["a", "b", "c"], lambda x: x.upper())
result2 = transform_list([1, 2, 3], lambda x: x * 2)
print(f"transform_list(['a', 'b', 'c'], lambda x: x.upper()) -> {result1}")
print(f"transform_list([1, 2, 3], lambda x: x * 2) -> {result2}")