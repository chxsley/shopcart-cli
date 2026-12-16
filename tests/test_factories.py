"""Дымовые тесты фабрик операций."""

import sys
import unittest
from pathlib import Path

# пакет лежит в папке src, поэтому добавляем её в пути поиска модулей
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shopcart.factories import (  # noqa: E402
    create_category_filter,
    create_discount_applier,
    create_pipeline,
)

ITEMS = [
    {"name": "Ноутбук", "price": 50000, "category": "электроника"},
    {"name": "Мышь", "price": 1000, "category": "электроника"},
    {"name": "Футболка", "price": 1500, "category": "одежда"},
]


class TestFactories(unittest.TestCase):
    def test_discount(self) -> None:
        discount = create_discount_applier(10)
        result = discount([ITEMS[1]])
        self.assertEqual(result[0]["price"], 900.0)

    def test_category_filter(self) -> None:
        only_clothes = create_category_filter("одежда")
        result = only_clothes(ITEMS)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Футболка")

    def test_pipeline_closure(self) -> None:
        pipe = create_pipeline([
            create_category_filter("электроника"),
            create_discount_applier(10),
        ])
        result = pipe(ITEMS)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[1]["price"], 900.0)
        # исходный список не должен измениться
        self.assertEqual(ITEMS[0]["price"], 50000)


if __name__ == "__main__":
    unittest.main()
