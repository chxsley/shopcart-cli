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
    create_tax_calculator,
)

ITEMS = [
    {"name": "Ноутбук", "price": 50000, "category": "электроника"},
    {"name": "Мышь", "price": 1000, "category": "электроника"},
    {"name": "Футболка", "price": 1500, "category": "одежда"},
]


class TestFactories(unittest.TestCase):
    def test_discount_10_percent(self):
        discount = create_discount_applier(10)
        result = discount([ITEMS[1]])
        self.assertEqual(result[0]["price"], 900.0)

    def test_discounts_are_independent(self):
        discount_10 = create_discount_applier(10)
        discount_50 = create_discount_applier(50)
        self.assertEqual(discount_10([ITEMS[1]])[0]["price"], 900.0)
        self.assertEqual(discount_50([ITEMS[1]])[0]["price"], 500.0)

    def test_category_filter(self):
        only_clothes = create_category_filter("одежда")
        result = only_clothes(ITEMS)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["name"], "Футболка")

    def test_tax_20_percent(self):
        with_tax = create_tax_calculator(0.2)
        self.assertEqual(with_tax([ITEMS[1]])[0]["price"], 1200.0)

    def test_pipeline_applies_operations_left_to_right(self):
        pipeline = create_pipeline([
            create_category_filter("электроника"),
            create_discount_applier(10),
            create_tax_calculator(0.2),
        ])
        result = pipeline(ITEMS)
        self.assertEqual(result[0]["price"], 54000.0)
        self.assertEqual(result[1]["price"], 1080.0)

    def test_source_list_is_not_changed(self):
        create_discount_applier(10)(ITEMS)
        self.assertEqual(ITEMS[0]["price"], 50000)

    def test_empty_input(self):
        self.assertEqual(create_category_filter("еда")([]), [])
        self.assertEqual(create_discount_applier(10)([]), [])


if __name__ == "__main__":
    unittest.main()
