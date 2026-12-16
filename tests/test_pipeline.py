"""Дымовые тесты конвейера."""

import sys
import unittest
from pathlib import Path

# пакет лежит в папке src, поэтому добавляем её в пути поиска модулей
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shopcart.factories import (  # noqa: E402
    create_category_filter,
    create_discount_applier,
    create_tax_calculator,
)
from shopcart.pipeline import CheckoutPipeline  # noqa: E402

ITEMS = [
    {"name": "Ноутбук", "price": 50000, "category": "электроника"},
    {"name": "Мышь", "price": 1000, "category": "электроника"},
    {"name": "Футболка", "price": 1500, "category": "одежда"},
]


class TestPipeline(unittest.TestCase):
    def test_process_order_and_len(self) -> None:
        steps = [
            create_category_filter("электроника"),
            create_discount_applier(10),
        ]
        pipeline = CheckoutPipeline(steps, verbose=False)

        self.assertEqual(len(pipeline), 2)
        result = pipeline.process(ITEMS)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["price"], 45000.0)

    def test_iter_returns_operations(self) -> None:
        first = create_category_filter("одежда")
        second = create_tax_calculator(0.2)
        pipeline = CheckoutPipeline([first, second], verbose=False)

        self.assertEqual(list(pipeline), [first, second])


if __name__ == "__main__":
    unittest.main()
