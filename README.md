# shopcart-cli

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License: MIT](https://img.shields.io/badge/license-MIT-green)
![Tests](https://img.shields.io/badge/tests-unittest-brightgreen)

Консольная утилита для обработки списка товаров из корзины покупок:
скидки, налоги, фильтрация по категории и сводная статистика.
Построена на коде лабораторной работы №8 (замыкания, декораторы, классы).

Репозиторий: https://github.com/chxsley/shopcart-cli

## Вариант и предметная область

- Вариант Л.Р. №8: **Closure_6** «Корзина покупок (Shopping Cart)»
- Предметная область: товары в корзине (название, цена, категория)
- Тип данных на входе: `list[dict]`

## Формат входных данных

Выбран **JSON**, потому что товар - это запись из нескольких полей
(`name`, `price`, `category`), а такие данные удобно хранить в `.json`.

Пример `data/input.json`:

```json
[
  {"name": "Ноутбук", "price": 50000, "category": "электроника"},
  {"name": "Мышь", "price": 1000, "category": "электроника"},
  {"name": "Книга", "price": 800, "category": "книги"}
]
```

## Структура проекта

```
shopcart-cli/
├── README.md
├── LICENSE
├── requirements.txt
├── .gitignore
├── main.py                      точка входа (CLI)
├── data/
│   ├── input.json               входные данные
│   ├── output.json              результат (в .gitignore)
│   └── app.log                  журнал работы (в .gitignore)
├── src/
│   └── shopcart/
│       ├── __init__.py          версия и публичный API
│       ├── factories/           фабрики-замыкания (ЛР 8, задание 1)
│       ├── decorators/          декораторы (ЛР 8, задание 2)
│       ├── analyzers/           класс ShoppingCart и статистика
│       └── pipeline/            класс CheckoutPipeline (ЛР 8, задание 4)
├── tests/                       тесты на unittest
└── examples/
    └── demo_usage.sh            примеры запуска
```

## Установка и требования

- Python 3.9 или новее
- Внешних библиотек нет, устанавливать ничего не нужно:

```bash
git clone https://github.com/chxsley/shopcart-cli.git
cd shopcart-cli
```

## Примеры запуска

```bash
# 1. скидка 10% на все товары, результат в data/output.json
python main.py -i data/input.json --percent 10

# 2. только электроника, скидка и налог, подробный вывод шагов
python main.py -i data/input.json --category электроника --percent 10 --rate 0.2 -v

# 3. анализатор: применяет операции и показывает историю
python main.py -i data/input.json --mode analyze --percent 10 --rate 0.2

# 4. статистика по товарам
python main.py -i data/input.json --mode stats

# 5. справка
python main.py --help
```

## Аргументы командной строки

| Аргумент | Коротко | Тип | Обязательный | По умолчанию | Назначение |
|---|---|---|---|---|---|
| `--input` | `-i` | str | да | - | путь к входному JSON-файлу |
| `--output` | `-o` | str | нет | `data/output.json` | путь к выходному файлу |
| `--mode` | `-m` | str (`process`, `analyze`, `stats`) | нет | `process` | режим работы |
| `--verbose` | `-v` | флаг | нет | `False` | подробный вывод шагов |
| `--percent` | - | float | нет | - | скидка в процентах |
| `--category` | - | str | нет | - | оставить только эту категорию |
| `--rate` | - | float | нет | - | налог в долях (0.2 = 20%) |

Если ни `--percent`, ни `--category`, ни `--rate` не заданы, утилита
выводит предупреждение и возвращает данные без изменений.

## Режимы работы

- `process` - прогоняет данные через конвейер (`CheckoutPipeline`),
  собранный из фабрик, и записывает результат в файл.
- `analyze` - применяет операции через анализатор (`ShoppingCart`),
  выводит корзину, историю операций и размер. Файл не записывается.
- `stats` - выводит сводную статистику. Показатели: количество товаров,
  минимальная цена, максимальная цена, средняя цена, список категорий.

## Коды выхода

| Код | Ситуация |
|---|---|
| 0 | успех (в том числе пустой входной файл - с предупреждением) |
| 1 | файла нет, путь указывает на папку или нет прав на чтение |
| 2 | нет прав на запись выходного файла |
| 3 | битый JSON или неверная структура данных |

## Журнал работы

Утилита дописывает записи в `data/app.log` в формате
`[2026-11-15 14:32:01] [INFO] сообщение`. Уровни: INFO, WARNING, ERROR.

## Тесты

```bash
python -m unittest discover tests -v
```

## Автор

Семериков Иван, группа ИТ-1
