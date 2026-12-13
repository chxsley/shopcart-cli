"""shopcart - пакет для обработки товаров из корзины покупок."""

__version__ = "1.0.0"

from .analyzers import ShoppingCart, collect_stats
from .decorators import count_calls, log_calls, retry
from .factories import (
    create_category_filter,
    create_discount_applier,
    create_pipeline,
    create_tax_calculator,
)
from .pipeline import CheckoutPipeline

__all__ = [
    "CheckoutPipeline",
    "ShoppingCart",
    "collect_stats",
    "count_calls",
    "create_category_filter",
    "create_discount_applier",
    "create_pipeline",
    "create_tax_calculator",
    "log_calls",
    "retry",
    "__version__",
]
