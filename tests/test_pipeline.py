"""Дымовые тесты конвейера."""

import io
import sys
import unittest
from contextlib import redirect_stdout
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


def make_operations():
    return [
        create_category_filter("электроника"),
        create_discount_applier(10),
        create_tax_calculator(0.2),
    ]


class TestCheckoutPipeline(unittest.TestCase):
    def test_process_result(self):
        pipeline = CheckoutPipeline(make_operations(), verbose=False)
        result = pipeline.process(ITEMS)
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["price"], 54000.0)

    def test_len(self):
        self.assertEqual(len(CheckoutPipeline(make_operations())), 3)

    def test_iter_returns_operations_in_order(self):
        names = []
        for operation in CheckoutPipeline(make_operations()):
            names.append(operation.__name__)
        self.assertEqual(
            names, ["категория 'электроника'", "скидка 10%", "налог 0.2"])

    def test_verbose_prints_every_step(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            CheckoutPipeline(make_operations(), verbose=True).process(ITEMS)
        self.assertEqual(buffer.getvalue().count("Шаг"), 3)

    def test_quiet_mode_prints_nothing(self):
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            CheckoutPipeline(make_operations(), verbose=False).process(ITEMS)
        self.assertEqual(buffer.getvalue(), "")

    def test_source_list_is_not_changed(self):
        CheckoutPipeline(make_operations(), verbose=False).process(ITEMS)
        self.assertEqual(len(ITEMS), 3)
        self.assertEqual(ITEMS[0]["price"], 50000)


if __name__ == "__main__":
    unittest.main()
