# Отчёт по лабораторной работе №10

Вариант Л.Р. №8: Closure_6 «Корзина покупок», тип данных `list[dict]`,
формат `.json`. Репозиторий: https://github.com/chxsley/shopcart-cli

## Таблица аргументов CLI

См. раздел «Аргументы командной строки» в README.md.

## История коммитов

```
*   347127d (HEAD -> main) Merge branch 'feature/cli'
|\
| * d5f284d (feature/cli) chore: add sample input data
| * ffdb323 feat: implement file IO with pathlib, error handling and logging
| * 1c3385e feat: add CLI interface with argparse
|/
*   f8fcd80 Merge branch 'feature/refactoring'
|\
| * 24cd8a2 (feature/refactoring) test: add smoke tests for factories, decorators, analyzers and pipeline
| * 0a2e6c4 refactor: configure root package public API and version
| * 34c60a8 refactor: configure subpackage exports and add stats module
| * fd95138 refactor: remove demo code and add type annotations and docstrings
| * b392712 feat: add initial LR8 code to package modules
| * 1ad7b5a chore: create package directory structure and empty init files
|/
* bcd03ce chore: initialize project with gitignore, license and requirements
```

## Результат тестов

```
test_call_and_history (test_analyzers.TestAnalyzers.test_call_and_history) ... ok
test_collect_stats (test_analyzers.TestAnalyzers.test_collect_stats) ... ok
test_str_shows_first_three_items (test_analyzers.TestAnalyzers.test_str_shows_first_three_items) ... ok
test_count_calls_and_wraps (test_decorators.TestDecorators.test_count_calls_and_wraps) ... ok
test_log_calls_returns_result (test_decorators.TestDecorators.test_log_calls_returns_result) ... [LOG] Вызов 'multiply' с аргументами (3, 4)
[LOG] Результат: 12
ok
test_retry_succeeds_after_failures (test_decorators.TestDecorators.test_retry_succeeds_after_failures) ... ok
test_category_filter (test_factories.TestFactories.test_category_filter) ... ok
test_discount (test_factories.TestFactories.test_discount) ... ok
test_pipeline_closure (test_factories.TestFactories.test_pipeline_closure) ... ok
test_iter_returns_operations (test_pipeline.TestPipeline.test_iter_returns_operations) ... ok
test_process_order_and_len (test_pipeline.TestPipeline.test_process_order_and_len) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.002s

OK
```

## Негативные сценарии и коды выхода

| Сценарий | Команда | Ожидаемый код | Фактический вывод |
|---|---|---|---|
| успех | `python main.py -i data/input.json --percent 10` | 0 | `Результат сохранён: data\output.json (5 товаров)`, код `0` |
| нет файла | `python main.py -i missing.json` | 1 | `Ошибка: файл не найден: missing.json`, код `1` |
| это папка | `python main.py -i data/` | 1 | `Ошибка: это папка, а не файл: data`, код `1` |
| пустой файл | `python main.py -i data/empty.json` | 0 + предупреждение | `Предупреждение: Файл пустой, работаю с пустым списком`, код `0` |
| битый JSON | `python main.py -i data/broken.json` | 3 | `Ошибка: неверный формат файла data\broken.json`, код `3` |
| нет прав на запись | `python main.py -i data/input.json -o data/readonly.json` | 2 | `Ошибка: нет прав на запись в data\readonly.json`, код `2` |

Пустой и битый файл можно создать следующим образом:

```bash
echo "" > data/empty.json
echo "{ битый json" > data/broken.json
```

## Пример data/app.log

```
[2026-12-14 12:27:20] [INFO] Запуск shopcart-cli v1.0.0
[2026-12-14 12:27:20] [INFO] Аргументы: {'input': 'data/input.json', 'output': 'data/output.json', 'mode': 'process', 'verbose': False, 'percent': None, 'category': None, 'rate': None}
[2026-12-14 12:27:20] [INFO] Загружен файл: data\input.json (301 символов)
[2026-12-14 12:27:20] [INFO] Загружено товаров: 5
[2026-12-14 12:27:20] [INFO] Режим работы: process
[2026-12-14 12:27:20] [WARNING] Фильтры не заданы, данные без изменений
[2026-12-14 12:27:20] [INFO] Результат сохранён: data\output.json (5 товаров)
[2026-12-14 12:27:20] [INFO] Завершено успешно (код 0)
[2026-12-14 12:27:33] [INFO] Запуск shopcart-cli v1.0.0
[2026-12-14 12:27:33] [INFO] Аргументы: {'input': 'missing.json', 'output': 'data/output.json', 'mode': 'process', 'verbose': False, 'percent': None, 'category': None, 'rate': None}
```
