"""Дымовые тесты декораторов."""

import io
import sys
import unittest
from contextlib import redirect_stdout
from pathlib import Path

# пакет лежит в папке src, поэтому добавляем её в пути поиска модулей
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shopcart.decorators import count_calls, log_calls, retry  # noqa: E402


class TestDecorators(unittest.TestCase):
    def test_log_calls_returns_result_and_keeps_name(self):
        @log_calls
        def add(a, b):
            """Складывает два числа."""
            return a + b

        with redirect_stdout(io.StringIO()):
            result = add(3, 5)
        self.assertEqual(result, 8)
        self.assertEqual(add.__name__, "add")
        self.assertEqual(add.__doc__, "Складывает два числа.")

    def test_count_calls_counts_each_function_separately(self):
        @count_calls
        def first():
            pass

        @count_calls
        def second():
            pass

        first()
        first()
        second()
        self.assertEqual(first.call_count, 2)
        self.assertEqual(second.call_count, 1)

    def test_retry_succeeds_on_third_attempt(self):
        attempts = {"count": 0}

        @retry(times=3)
        def flaky():
            attempts["count"] += 1
            if attempts["count"] < 3:
                raise ConnectionError("нет связи")
            return "ok"

        self.assertEqual(flaky(), "ok")
        self.assertEqual(attempts["count"], 3)

    def test_retry_raises_last_exception(self):
        @retry(times=2)
        def broken():
            raise ConnectionError("банк недоступен")

        with self.assertRaises(ConnectionError):
            broken()

    def test_retry_wrong_times(self):
        with self.assertRaises(ValueError):
            retry(times=0)


if __name__ == "__main__":
    unittest.main()
