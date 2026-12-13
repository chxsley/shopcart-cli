# Лабораторная работа №8, Closure_6 «Корзина покупок (Shopping Cart)»
# Задание 3. Класс ShoppingCart

#Задача:
# Создать класс-корзину, который хранит список товаров и применяет к ним
# операции из Задания 1. Класс должен "вести себя как список товаров"
# благодаря магическим методам

#Требования:
# 1. Конструктор принимает начальный список товаров
# 2. Атрибуты: _items текущий список товаров,
#       _history список имён применённых операций (обычный атрибут)
# 3. Магические методы:
#       __call__(operation) применяет операцию к товарам, МУТИРУЕТ текущий
#               объект и добавляет имя операции в _history;
#       __len__() количество товаров в корзине;
#       __str__() красивое представление (первые 3 товара)
# 4. Метод history() возвращает список имён применённых операций

#Ограничения:
# __call__ обязательно обновляет _history (иначе -0.5 балла);
# __str__ не должен выводить "мусор" вроде адреса в памяти (иначе -0.5 балла);
# в демонстрации: создать объект, применить 2-3 операции, вывести историю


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
    """Фабрика: прибавляет налог rate к ценам"""

    def add_tax(items):
        result = []
        for item in items:
            new_price = round(item["price"] * (1 + rate), 2)
            new_item = {"name": item["name"], "price": new_price, "category": item["category"]}
            result.append(new_item)
        return result

    add_tax.__name__ = "налог " + str(rate)
    return add_tax


class ShoppingCart:
    """Корзина покупок: хранит товары и историю применённых операций"""

    def __init__(self, items):
        self._items = list(items)
        self._history = []

    def __call__(self, operation):
        self._items = operation(self._items)
        self._history.append(operation.__name__)
        return self

    def __len__(self):
        return len(self._items)

    def __str__(self):
        if len(self._items) == 0:
            return "Корзина пуста"
        
        parts = []
        for item in self._items[:3]:
            parts.append(item["name"] + " - " + str(item["price"]))
        text = ", ".join(parts)
        if len(self._items) > 3:
            text += ", ..."
        return "Корзина (" + str(len(self._items)) + " шт.): " + text

    def history(self):
        """Список имён применённых операций"""
        return list(self._history)


if __name__ == "__main__":
    items = [
        {"name": "Ноутбук", "price": 50000, "category": "электроника"},
        {"name": "Мышь", "price": 1000, "category": "электроника"},
        {"name": "Футболка", "price": 1500, "category": "одежда"},
        {"name": "Книга", "price": 800, "category": "книги"},
    ]

    cart = ShoppingCart(items)
    print("Создали корзину")
    print("len(cart) =", len(cart))
    print(cart)
    print("История:", cart.history())

    print("\nПрименяем скидку 10%:")
    cart(create_discount_applier(10))
    print(cart)

    print("\nПрименяем налог 0.2:")
    cart(create_tax_calculator(0.2))
    print(cart)

    print("\nОставляем только электронику:")
    cart(create_category_filter("электроника"))
    print("len(cart) =", len(cart))
    print(cart)

    print("\nИстория операций:", cart.history())
    print("Исходный список items не тронут, цена ноутбука:", items[0]["price"])


#Примеры:
# Вход: ShoppingCart из 4 товаров, len(cart) Ожидаемый вывод: 4
# Вход: cart(скидка 10%), cart(налог 0.2) Ожидаемый вывод: цены изменились
# Вход: cart.history() Ожидаемый вывод: ['скидка 10%', 'налог 0.2']
# Вход: print(cart) при 5 товарах Ожидаемый вывод: первые 3 и "..."