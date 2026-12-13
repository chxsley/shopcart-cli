"""Подпакет анализа корзины покупок."""

from .analyzer import ShoppingCart
from .stats import collect_stats

__all__ = ["ShoppingCart", "collect_stats"]
