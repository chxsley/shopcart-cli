"""Точка входа shopcart-cli: консольная утилита для обработки товаров.

main.py только разбирает аргументы, собирает конвейер из фабрик пакета
shopcart и вызывает его классы. Сама обработка находится в src/shopcart.
"""

import argparse
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "src"))

from shopcart.analyzers import ShoppingCart, collect_stats  # noqa: E402
from shopcart.factories import (  # noqa: E402
    create_category_filter,
    create_discount_applier,
    create_tax_calculator,
)
from shopcart.pipeline import CheckoutPipeline  # noqa: E402

EXAMPLES = """примеры:
  python main.py -i data/input.json --percent 10
  python main.py -i data/input.json --category электроника --rate 0.2 -v
  python main.py -i data/input.json --mode analyze --percent 10 --rate 0.2
  python main.py -i data/input.json --mode stats
"""


def parse_args() -> argparse.Namespace:
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Утилита для обработки списка товаров из JSON-файла.",
        epilog=EXAMPLES,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-i", "--input", type=str, required=True,
        help="путь к входному JSON-файлу со списком товаров")
    parser.add_argument(
        "-o", "--output", type=str, default="data/output.json",
        help="путь к выходному файлу (по умолчанию: %(default)s)")
    parser.add_argument(
        "-m", "--mode", choices=["process", "analyze", "stats"],
        default="process",
        help="режим работы: process - конвейер и запись в файл, "
             "analyze - применение через анализатор и история операций, "
             "stats - сводная статистика (по умолчанию: %(default)s)")
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="подробный вывод: показывать каждый шаг обработки")
    parser.add_argument(
        "--percent", type=float, default=None,
        help="скидка в процентах, например 10")
    parser.add_argument(
        "--category", type=str, default=None,
        help="оставить только товары этой категории")
    parser.add_argument(
        "--rate", type=float, default=None,
        help="налог в долях, например 0.2 для 20%%")
    return parser.parse_args()


def build_operations(args: argparse.Namespace) -> list:
    """Собирает операции из фабрик по заданным аргументам."""
    operations = []
    if args.category is not None:
        operations.append(create_category_filter(args.category))
    if args.percent is not None:
        operations.append(create_discount_applier(args.percent))
    if args.rate is not None:
        operations.append(create_tax_calculator(args.rate))
    return operations


def mode_process(data: list[dict], args: argparse.Namespace) -> list[dict]:
    """Режим process: прогоняет данные через конвейер."""
    operations = build_operations(args)
    if not operations:
        print("Предупреждение: фильтры не заданы - возвращаю исходные данные")
        return data
    pipeline = CheckoutPipeline(operations, verbose=args.verbose)
    return pipeline.process(data)


def mode_analyze(data: list[dict], args: argparse.Namespace) -> None:
    """Режим analyze: применяет операции через анализатор (ShoppingCart)."""
    operations = build_operations(args)
    if not operations:
        print("Предупреждение: фильтры не заданы - данные без изменений")
    cart = ShoppingCart(data)
    for operation in operations:
        cart(operation)
        if args.verbose:
            print("Шаг:", operation.__name__, "->", len(cart), "шт.")
    print(cart)
    print("История операций:", cart.history())
    print("Размер корзины:", len(cart))


def mode_stats(data: list[dict], args: argparse.Namespace) -> None:
    """Режим stats: выводит сводную статистику по товарам."""
    cart = ShoppingCart(data)
    stats = collect_stats(data)
    print("Количество товаров:", len(cart))
    if stats["count"] == 0:
        print("Данных для статистики нет")
        return
    print("Минимальная цена:", stats["min_price"])
    print("Максимальная цена:", stats["max_price"])
    print("Средняя цена:", stats["avg_price"])
    print("Категории:", ", ".join(stats["categories"]))


def main() -> int:
    """Главная функция. Возвращает код выхода (0 - успех)."""
    args = parse_args()
    input_path = Path(args.input)
    output_path = Path(args.output)

    data = json.loads(input_path.read_text(encoding="utf-8"))

    if args.mode == "process":
        result = mode_process(data, args)
        output_path.write_text(
            json.dumps(result, ensure_ascii=False, indent=2),
            encoding="utf-8")
        print(f"Готово: {len(result)} товаров сохранено в {output_path}")
    elif args.mode == "analyze":
        mode_analyze(data, args)
    else:
        mode_stats(data, args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
