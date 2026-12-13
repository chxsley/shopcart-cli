"""Сводная статистика по товарам (для режима stats в CLI)."""


def collect_stats(items: list[dict]) -> dict:
    """Считает статистику: количество, цены и список категорий.

    Для пустого списка цены равны None, а категории - пустой список.
    """
    stats = {
        "count": len(items),
        "min_price": None,
        "max_price": None,
        "avg_price": None,
        "categories": [],
    }
    if len(items) == 0:
        return stats

    prices = []
    categories = []
    for item in items:
        prices.append(item["price"])
        if item["category"] not in categories:
            categories.append(item["category"])

    stats["min_price"] = min(prices)
    stats["max_price"] = max(prices)
    stats["avg_price"] = round(sum(prices) / len(prices), 2)
    stats["categories"] = sorted(categories)
    return stats
