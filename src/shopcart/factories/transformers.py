"""Фабрики операций над списком товаров (ЛР 8, задание 1).

Каждая фабрика принимает параметры и возвращает новую функцию-замыкание,
которая помнит эти параметры. Товар - словарь вида
{"name": ..., "price": ..., "category": ...}.
"""

from typing import Callable

Operation = Callable[[list[dict]], list[dict]]


def create_discount_applier(percent: float) -> Operation:
    """Фабрика: возвращает функцию, применяющую скидку percent% к ценам."""

    def apply_discount(items: list[dict]) -> list[dict]:
        result = []
        for item in items:
            new_price = round(item["price"] * (1 - percent / 100), 2)
            new_item = {
                "name": item["name"],
                "price": new_price,
                "category": item["category"],
            }
            result.append(new_item)
        return result

    apply_discount.__name__ = "скидка " + str(percent) + "%"
    return apply_discount


def create_category_filter(category: str) -> Operation:
    """Фабрика: возвращает функцию, оставляющую товары одной категории."""

    def filter_by_category(items: list[dict]) -> list[dict]:
        result = []
        for item in items:
            if item["category"] == category:
                result.append(item)
        return result

    filter_by_category.__name__ = "категория '" + category + "'"
    return filter_by_category


def create_tax_calculator(rate: float) -> Operation:
    """Фабрика: возвращает функцию, прибавляющую налог rate к ценам."""

    def add_tax(items: list[dict]) -> list[dict]:
        result = []
        for item in items:
            new_price = round(item["price"] * (1 + rate), 2)
            new_item = {
                "name": item["name"],
                "price": new_price,
                "category": item["category"],
            }
            result.append(new_item)
        return result

    add_tax.__name__ = "налог " + str(rate)
    return add_tax


def create_pipeline(operations: list[Operation]) -> Operation:
    """Фабрика: возвращает функцию, применяющую операции слева направо."""
    operations = list(operations)

    def run_pipeline(items: list[dict]) -> list[dict]:
        for operation in operations:
            items = operation(items)
        return items

    return run_pipeline
