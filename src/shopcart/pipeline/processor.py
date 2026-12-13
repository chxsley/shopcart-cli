"""Конвейер оформления заказа (ЛР 8, задание 4)."""

from typing import Callable


def items_to_text(items: list[dict]) -> str:
    """Вспомогательная функция: товары одной строкой для печати."""
    if len(items) == 0:
        return "(пусто)"
    parts = []
    for item in items:
        parts.append(item["name"] + " - " + str(item["price"]))
    return ", ".join(parts)


class CheckoutPipeline:
    """Конвейер оформления заказа: применяет операции по очереди."""

    def __init__(self, operations: list[Callable], verbose: bool = True):
        """operations - список операций; verbose - печатать ли шаги.

        По умолчанию verbose=True, как в ЛР 8 (шаги печатаются всегда).
        """
        self._operations = list(operations)
        self._verbose = verbose

    def process(self, items: list[dict]) -> list[dict]:
        """Применяет все операции слева направо, печатая каждый шаг."""
        if self._verbose:
            print("Исходные товары:", items_to_text(items))
        step = 1
        for operation in self._operations:
            items = operation(items)
            if self._verbose:
                print("Шаг", step, "-", operation.__name__,
                      "->", items_to_text(items))
            step += 1
        return items

    def __len__(self) -> int:
        return len(self._operations)

    def __iter__(self):
        return iter(self._operations)
