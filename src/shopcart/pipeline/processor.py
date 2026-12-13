# Лабораторная работа №8, Closure_6 «Корзина покупок (Shopping Cart)»
# Задание 4. CheckoutPipeline конвейер оформления заказа

#Задача:
# Создать класс-конвейер, который принимает список операций и применяет их
# к товарам последовательно. Конвейер должен показывать промежуточные результаты.

#Требования:
# 1. Конструктор принимает список операций (из Задания 1)
# 2. Метод process(items) применяет все операции последовательно и
#       возвращает финальный результат На каждом шаге выводит в консоль имя
#       операции и промежуточный результат (простое логирование через print)
# 3. Магические методы:
#       __len__() количество операций в конвейере;
#       __iter__() итерация по операциям (возвращает сами операции)

#Ограничения:
# 1. операции применяются в правильном порядке (слева направо), иначе -0.5 балла;
# 2. обязательно логирование промежуточных результатов, иначе -0.5 балла


def create_discount_applier(percent: float):
    """Фабрика: скидка percent% к ценам."""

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
    """Фабрика: оставляет товары одной категории."""

    def filter_by_category(items):
        result = []
        for item in items:
            if item["category"] == category:
                result.append(item)
        return result

    filter_by_category.__name__ = "категория '" + category + "'"
    return filter_by_category


def create_tax_calculator(rate: float):
    """Фабрика: прибавляет налог rate к ценам."""

    def add_tax(items):
        result = []
        for item in items:
            new_price = round(item["price"] * (1 + rate), 2)
            new_item = {"name": item["name"], "price": new_price, "category": item["category"]}
            result.append(new_item)
        return result

    add_tax.__name__ = "налог " + str(rate)
    return add_tax


def items_to_text(items):
    """Вспомогательная функция: товары одной строкой для печати."""
    if len(items) == 0:
        return "(пусто)"
    parts = []
    for item in items:
        parts.append(item["name"] + " - " + str(item["price"]))
    return ", ".join(parts)



class CheckoutPipeline:
    """Конвейер оформления заказа: применяет операции по очереди"""

    def __init__(self, operations):
        self._operations = list(operations)

    def process(self, items):
        """Применяет все операции слева направо, печатая каждый шаг."""
        print("Исходные товары:", items_to_text(items))
        step = 1
        for operation in self._operations:
            items = operation(items)
            print("Шаг", step, "-", operation.__name__, "->", items_to_text(items))
            step += 1
        return items

    def __len__(self):
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)


if __name__ == "__main__":
    items = [
        {"name": "Ноутбук", "price": 50000, "category": "электроника"},
        {"name": "Мышь", "price": 1000, "category": "электроника"},
        {"name": "Футболка", "price": 1500, "category": "одежда"},
        {"name": "Книга", "price": 800, "category": "книги"},
    ]

    pipeline = CheckoutPipeline([
        create_category_filter("электроника"),
        create_discount_applier(10),
        create_tax_calculator(0.2),
    ])

    print("Операций в конвейере: len(pipeline) =", len(pipeline))
    print("Список операций (через for по конвейеру):")
    for operation in pipeline:
        print(" -", operation.__name__)

    print("\nЗапуск конвейера:")
    result = pipeline.process(items)

    print("\nФинальный результат:", items_to_text(result))
    print("Исходные товары не изменились:", items_to_text(items))


#Примеры:
# Вход: операции [фильтр "электроника", скидка 10%, налог 0.2], len(pipeline)
#       Ожидаемый вывод: 3
# Вход: pipeline.process(items)
#       Ожидаемый вывод: три шага с промежуточными результатами, затем итог
# Вход: for op in pipeline
#       Ожидаемый вывод: имена операций по очереди