"""Класс-анализатор корзины покупок (ЛР 8, задание 3)."""

from typing import Callable


class ShoppingCart:
    """Корзина покупок: хранит товары и историю применённых операций."""

    def __init__(self, items: list[dict]):
        """Создаёт корзину; список товаров копируется."""
        self._items = list(items)
        self._history = []

    def __call__(self, operation: Callable) -> "ShoppingCart":
        """Применяет операцию к товарам и записывает её имя в историю."""
        self._items = operation(self._items)
        self._history.append(operation.__name__)
        return self

    def __len__(self) -> int:
        return len(self._items)

    def __str__(self) -> str:
        if len(self._items) == 0:
            return "Корзина пуста"

        parts = []
        for item in self._items[:3]:
            parts.append(item["name"] + " - " + str(item["price"]))
        text = ", ".join(parts)
        if len(self._items) > 3:
            text += ", ..."
        return "Корзина (" + str(len(self._items)) + " шт.): " + text

    def history(self) -> list[str]:
        """Список имён применённых операций."""
        return list(self._history)
