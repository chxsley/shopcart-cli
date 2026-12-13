# Лабораторная работа №8, Closure_6 «Корзина покупок (Shopping Cart)»
# Задание 1. Фабрика операций с товарами (замыкания)

#Задача:
# Написать набор фабрик функций. Каждая фабрика принимает параметры и
# возвращает НОВУЮ функцию (замыкание), которая "помнит" эти параметры
# Товар словарь: {"name": ..., "price": ..., "category": ...}
# Каждая созданная операция принимает список товаров и возвращает новый список

#Требования:
# 1. create_discount_applier(percent) функция, применяющая скидку percent%
#   к цене каждого товара
# 2. create_category_filter(category) функция, оставляющая только товары
#   заданной категории
# 3. create_tax_calculator(rate) функция, прибавляющая налог rate (в долях,
#   например 0.2 для 20%) к цене каждого товара
# 4. create_pipeline(operations) функция, применяющая список операций
#   последовательно (слева направо)

#Ограничения:
# параметры НЕЛЬЗЯ хранить в глобальных переменных (global) только в замыкании;
# у каждой созданной функции своё независимое значение параметра;
# исходный список товаров не должен меняться


def create_discount_applier(percent: float):
    """Фабрика: возвращает функцию, применяющую скидку percent% к ценам"""
 
    def apply_discount(items):
        result = []
        for item in items:
            new_price = round(item["price"] * (1 - percent / 100), 2)
            new_item = {"name": item["name"], "price": new_price, "category": item["category"]}
            result.append(new_item)
        return result

    apply_discount.__name__ = "скидка " + str(percent) + "%"
    return apply_discount
 
 
def create_category_filter(category: str):
    """Фабрика: возвращает функцию, оставляющую товары только одной категории"""
 
    def filter_by_category(items):
        result = []
        for item in items:
            if item["category"] == category:
                result.append(item)
        return result
 
    filter_by_category.__name__ = "категория '" + category + "'"
    return filter_by_category
 
 
def create_tax_calculator(rate: float):
    """Фабрика: возвращает функцию, прибавляющую налог rate к ценам"""
 
    def add_tax(items):
        result = []
        for item in items:
            new_price = round(item["price"] * (1 + rate), 2)
            new_item = {"name": item["name"], "price": new_price, "category": item["category"]}
            result.append(new_item)
        return result
 
    add_tax.__name__ = "налог " + str(rate)
    return add_tax
 
 
def create_pipeline(operations):
    """Фабрика: возвращает функцию, применяющую операции по очереди (слева направо)"""
    operations = list(operations)
 
    def run_pipeline(items):
        for operation in operations:
            items = operation(items)
        return items
 
    return run_pipeline
 
 
def items_to_text(items):
    """Вспомогательная функция: товары одной строкой для печати"""
    parts = []
    for item in items:
        parts.append(item["name"] + " - " + str(item["price"]))
    return ", ".join(parts)
 
 
if __name__ == "__main__":
    items = [
        {"name": "Ноутбук", "price": 50000, "category": "электроника"},
        {"name": "Мышь", "price": 1000, "category": "электроника"},
        {"name": "Футболка", "price": 1500, "category": "одежда"},
        {"name": "Книга", "price": 800, "category": "книги"},
    ]
    print("Исходные товары:", items_to_text(items))
    print()

    discount_10 = create_discount_applier(10)
    discount_50 = create_discount_applier(50)
    print("Скидка 10%:", items_to_text(discount_10(items)))
    print("Скидка 50%:", items_to_text(discount_50(items)))
    print()

    only_clothes = create_category_filter("одежда")
    print("Только одежда:", items_to_text(only_clothes(items)))
    print()

    with_tax = create_tax_calculator(0.2)
    print("С налогом 20%:", items_to_text(with_tax(items)))
    print()

    pipeline = create_pipeline([
        create_category_filter("электроника"),
        create_discount_applier(10),
        create_tax_calculator(0.2),
    ])
    print("Конвейер:", items_to_text(pipeline(items)))
    print()
 
    print("Исходные товары не изменились:", items_to_text(items))



#Примеры:
# Вход: скидка 10% к товару с ценой 1000 Ожидаемый вывод: цена 900.0
# Вход: фильтр "одежда" по 4 товарам Ожидаемый вывод: только футболка
# Вход: налог 0.2 к товару с ценой 1000 Ожидаемый вывод: цена 1200.0
# Вход: конвейер [фильтр "электроника", скидка 10%, налог 0.2]
#   Ожидаемый вывод: Ноутбук 54000.0, Мышь 1080.0