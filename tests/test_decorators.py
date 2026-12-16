"""Дымовые тесты декораторов."""

import sys
import unittest
from pathlib import Path

# пакет лежит в папке src, поэтому добавляем её в пути поиска модулей
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from shopcart.decorators import count_calls, log_calls, retry  # noqa: E402


class TestDecorators(unittest.TestCase):
    def test_count_calls_and_wraps(self) -> None:
        @count_calls
        def double(x: int) -> int:
            """Удваивает число."""
            return x * 2

        double(1)
        double(2)
        self.assertEqual(double.call_count, 2)
        self.assertEqual(double.__name__, "double")
        self.assertEqual(double.__doc__, "Удваивает число.")

    def test_log_calls_returns_result(self) -> None:
        @log_calls
        def multiply(a: int, b: int) -> int:
            return a * b

        self.assertEqual(multiply(3, 4), 12)

    def test_retry_succeeds_after_failures(self) -> None:
        attempts = 0

        @retry(times=3)
        def flaky() -> str:
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise ConnectionError("нет связи")
            return "готово"

        self.assertEqual(flaky(), "готово")
        self.assertEqual(attempts, 3)


if __name__ == "__main__":
    unittest.main()
