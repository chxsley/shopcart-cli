"""Точка входа shopcart-cli: консольная утилита для обработки товаров.

main.py только разбирает аргументы, читает и пишет файлы, собирает
конвейер из фабрик пакета shopcart и вызывает его классы.
Сама обработка данных находится в пакете src/shopcart.
"""

import argparse
import json
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(BASE_DIR / "src"))

from shopcart import __version__  # noqa: E402
from shopcart.analyzers import ShoppingCart, collect_stats  # noqa: E402
from shopcart.factories import (  # noqa: E402
    create_category_filter,
    create_discount_applier,
    create_tax_calculator,
)
from shopcart.pipeline import CheckoutPipeline  # noqa: E402

LOG_FILE = BASE_DIR / "data" / "app.log"

EXAMPLES = """примеры:
  python main.py -i data/input.json --percent 10
  python main.py -i data/input.json --category электроника --rate 0.2 -v
  python main.py -i data/input.json --mode analyze --percent 10 --rate 0.2
  python main.py -i data/input.json --mode stats

коды выхода:
  0 - успех, 1 - ошибка чтения файла, 2 - ошибка записи файла,
  3 - неверный формат данных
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


def write_log(message: str, level: str = "INFO") -> None:
    """Дописывает строку в data/app.log: [дата время] [УРОВЕНЬ] сообщение."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] [{level}] {message}\n"
    try:
        LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
        with LOG_FILE.open("a", encoding="utf-8") as file:
            file.write(line)
    except OSError as error:
        print(f"Предупреждение: не удалось записать лог ({error})")


def check_structure(data) -> None:
    """Проверяет формат: список товаров с полями name, price, category."""
    if not isinstance(data, list):
        raise ValueError("ожидался список товаров (JSON-массив)")
    for number, item in enumerate(data, start=1):
        if not isinstance(item, dict):
            raise ValueError(f"элемент №{number} не является объектом")
        for field in ("name", "price", "category"):
            if field not in item:
                raise ValueError(f"в элементе №{number} нет поля '{field}'")
        if not isinstance(item["price"], (int, float)):
            raise ValueError(f"в элементе №{number} цена не является числом")


def load_data(input_path: Path) -> list[dict]:
    """Читает JSON-файл со списком товаров.

    Исключения не ловит: их обрабатывает main() и выбирает код выхода.
    """
    if input_path.is_dir():
        raise IsADirectoryError(str(input_path))
    text = input_path.read_text(encoding="utf-8")
    write_log(f"Загружен файл: {input_path} ({len(text)} символов)")
    if text.strip() == "":
        print("Предупреждение: файл пустой, работаю с пустым списком")
        write_log("Файл пустой, работаю с пустым списком", "WARNING")
        return []
    data = json.loads(text)
    check_structure(data)
    write_log(f"Загружено товаров: {len(data)}")
    return data


def save_data(output_path: Path, items: list[dict]) -> None:
    """Записывает товары в JSON-файл, создавая папку при необходимости."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(items, ensure_ascii=False, indent=2)
    output_path.write_text(text, encoding="utf-8")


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
        write_log("Фильтры не заданы, данные без изменений", "WARNING")
        return data
    for operation in operations:
        write_log("Добавлен в конвейер: " + operation.__name__)
    pipeline = CheckoutPipeline(operations, verbose=args.verbose)
    result = pipeline.process(data)
    write_log(f"Конвейер выполнен: было {len(data)}, стало {len(result)}")
    return result


def mode_analyze(data: list[dict], args: argparse.Namespace) -> None:
    """Режим analyze: применяет операции через анализатор (ShoppingCart)."""
    operations = build_operations(args)
    if not operations:
        print("Предупреждение: фильтры не заданы - данные без изменений")
        write_log("Фильтры не заданы, данные без изменений", "WARNING")
    cart = ShoppingCart(data)
    for operation in operations:
        cart(operation)
        write_log(f"Применена операция '{operation.__name__}': "
                  f"в корзине {len(cart)} товаров")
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


def fail(message: str, code: int) -> int:
    """Печатает ошибку, пишет её в лог и возвращает код выхода."""
    print("Ошибка:", message, file=sys.stderr)
    write_log(message, "ERROR")
    return code


def main() -> int:
    """Главная функция. Возвращает код выхода (0 - успех)."""
    args = parse_args()
    write_log(f"Запуск shopcart-cli v{__version__}")
    write_log(f"Аргументы: {vars(args)}")

    input_path = Path(args.input)
    output_path = Path(args.output)

    try:
        data = load_data(input_path)
    except FileNotFoundError:
        return fail(f"файл не найден: {input_path}", 1)
    except IsADirectoryError:
        return fail(f"это папка, а не файл: {input_path}", 1)
    except PermissionError:
        return fail(f"нет прав на чтение файла: {input_path}", 1)
    except ValueError as error:
        return fail(f"неверный формат файла {input_path}: {error}", 3)
    except OSError as error:
        return fail(f"не удалось прочитать файл {input_path}: {error}", 1)

    write_log(f"Режим работы: {args.mode}")
    if args.mode == "process":
        result = mode_process(data, args)
        try:
            save_data(output_path, result)
        except PermissionError:
            return fail(f"нет прав на запись: {output_path}", 2)
        except OSError as error:
            return fail(f"не удалось записать {output_path}: {error}", 2)
        print(f"Готово: {len(result)} товаров сохранено в {output_path}")
        write_log(f"Результат сохранён: {output_path} ({len(result)} товаров)")
    elif args.mode == "analyze":
        mode_analyze(data, args)
    else:
        mode_stats(data, args)

    write_log("Завершено успешно (код 0)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
