"""Декораторы для функций обработки заказов (ЛР 8, задание 2)."""

import functools
from typing import Callable


def log_calls(func: Callable) -> Callable:
    """Декоратор: печатает имя, аргументы и результат каждого вызова."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("[LOG] Вызов '" + func.__name__ + "' с аргументами", args)
        result = func(*args, **kwargs)
        print("[LOG] Результат:", result)
        return result

    return wrapper


def count_calls(func: Callable) -> Callable:
    """Декоратор: считает вызовы, счётчик лежит в func.call_count."""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Декоратор с параметром: повторяет вызов до times раз при ошибке."""
    if times < 1:
        raise ValueError("times должно быть не меньше 1")

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
            raise last_exception

        return wrapper

    return decorator
