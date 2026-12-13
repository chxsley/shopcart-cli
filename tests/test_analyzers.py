"""Дымовые тесты класса-анализатора и статистики."""

import sys
import unittest
from pathlib import Path

# пакет лежит в папке src, поэтому добавляем её в пути поиска модулей
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shopcart.analyzers import ShoppingCart, collect_stats  # noqa: E402
from shopcart.factories import (  # noqa: E402
    create_category_filter,
    create_discount_applier,
)

ITEMS = [
    {"name": "Ноутбук", "price": 50000, "category": "электроника"},
    {"name": "Мышь", "price": 1000, "category": "электроника"},
    {"name": "Футболка", "price": 1500, "category": "одежда"},
    {"name": "Книга", "price": 800, "category": "книги"},
]


class TestShoppingCart(unittest.TestCase):
    def test_len(self):
        self.assertEqual(len(ShoppingCart(ITEMS)), 4)

    def test_call_changes_cart_and_history(self):
        cart = ShoppingCart(ITEMS)
        cart(create_category_filter("электроника"))
        cart(create_discount_applier(10))
        self.assertEqual(len(cart), 2)
        self.assertEqual(cart.history(),
                         ["категория 'электроника'", "скидка 10%"])

    def test_source_list_is_not_changed(self):
        cart = ShoppingCart(ITEMS)
        cart(create_discount_applier(50))
        self.assertEqual(ITEMS[0]["price"], 50000)

    def test_str_shows_first_three_items(self):
        text = str(ShoppingCart(ITEMS))
        self.assertIn("Ноутбук", text)
        self.assertNotIn("Книга", text)
        self.assertIn("...", text)

    def test_str_of_empty_cart(self):
        self.assertEqual(str(ShoppingCart([])), "Корзина пуста")


class TestStats(unittest.TestCase):
    def test_collect_stats(self):
        stats = collect_stats(ITEMS)
        self.assertEqual(stats["count"], 4)
        self.assertEqual(stats["min_price"], 800)
        self.assertEqual(stats["max_price"], 50000)
        self.assertEqual(stats["categories"],
                         ["книги", "одежда", "электроника"])

    def test_collect_stats_empty(self):
        stats = collect_stats([])
        self.assertEqual(stats["count"], 0)
        self.assertIsNone(stats["min_price"])


if __name__ == "__main__":
    unittest.main()
