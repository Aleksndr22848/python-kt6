print("="*50)
print("ЗАДАНИЕ 1")
print("="*50)
def format_price(price, currency="руб", discount=0):
    """
    Форматирует цену с учетом скидки
    Аргументы:
    price - цена
    currency - валюта (по умолчанию "руб")
    discount - скидка в процентах (по умолчанию 0)
    Возвращает строку с отформатированной ценой или сообщение об ошибке
    """
    if price < 0:
        return "Ошибка: цена не может быть отрицательной"
    if discount < 0 or discount > 100:
        return "Ошибка: скидка должна быть от 0 до 100"
    final_price = price * (1 - discount / 100)
    return f"{final_price:.2f} {currency}"
print(format_price(1500))
print(format_price(1500, "руб"))
print(format_price(1500, "руб", 20))
print(format_price(1500, "евро", 10))
print(format_price(-100, "руб", 10))  
print(format_price(1500, "руб", 150))  