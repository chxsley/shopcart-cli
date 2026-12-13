# Лабораторная работа №8, Closure_6 «Корзина покупок (Shopping Cart)»
# Задание 2. Декораторы для функций обработки заказов

#Задача:
# Реализовать три простых декоратора, которые добавляют функциям обработки
#   товаров дополнительные возможности

#Требования:
# 1. @log_calls выводит в консоль информацию о каждом вызове функции:
#       имя, аргументы, результат
# 2. @count_calls считает количество вызовов декорированной функции
#       Счётчик доступен через атрибут call_count у самой функции
# 3. @retry(times=3) при возникновении исключения повторяет вызов функции
#       до times раз. Если все попытки провалились пробрасывает ПОСЛЕДНЕЕ исключение

#Ограничения:
# в каждом декораторе обязателен @functools.wraps(func), чтобы сохранились
#       __name__ и __doc__ исходной функции (иначе -0.5 балла);
# использовать *args, **kwargs, чтобы декоратор работал с любой функцией;
# в @count_calls счётчик создаётся ВНЕ wrapper (иначе он обнулялся бы при каждом вызове);
# @retry декоратор с параметром, поэтому тройная вложенность:
#     retry(times) -> decorator(func) -> wrapper(*args, **kwargs).


import functools


def log_calls(func):
    """Декоратор: печатает имя, аргументы и результат каждого вызова"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("[LOG] Вызов '" + func.__name__ + "' с аргументами", args)
        result = func(*args, **kwargs)
        print("[LOG] Результат:", result)
        return result

    return wrapper


def count_calls(func):
    """Декоратор: считает вызовы функции, счётчик лежит в func.call_count"""

    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times=3):
    """Декоратор с параметром: повторяет вызов до times раз при исключении"""
    if times < 1:
        raise ValueError("times должно быть не меньше 1")

    def decorator(func):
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


@log_calls
def calculate_total(prices):
    return sum(prices)


@count_calls
def greet(name):
    return "Привет, " + name + "!"


@count_calls
def other():
    pass


payment = {"attempts": 0}


@retry(times=3)
def charge_card_flaky():
    """Оплата: первые две попытки падают, третья проходит"""
    payment["attempts"] += 1
    print("  попытка оплаты №", payment["attempts"])
    if payment["attempts"] < 3:
        raise ConnectionError("Нет связи с банком (попытка " + str(payment["attempts"]) + ")")
    return "Оплата прошла"


@retry(times=3)
def charge_card_broken():
    """Оплата, которая падает всегда"""
    raise ConnectionError("Банк недоступен")


if __name__ == "__main__":
    print("=== @log_calls ===")
    total = calculate_total([1000, 1500, 800])
    print("Итог:", total)
    print("Имя функции:", calculate_total.__name__, "| doc:", calculate_total.__doc__)

    print("\n=== @count_calls ===")
    print(greet("Мир"))
    print(greet("Python"))
    print(greet("Мир"))
    print("greet.call_count =", greet.call_count)
    other()
    print("greet.call_count =", greet.call_count, "(остался 3)")
    print("other.call_count =", other.call_count, "(независимый счётчик)")

    print("\n=== @retry(times=3) ===")
    print("Упала дважды, на третьей попытке успех:")
    print(" ", charge_card_flaky())
    print("\nПадает всегда:")
    try:
        charge_card_broken()
    except ConnectionError as e:
        print("  после 3 попыток пробросилась последняя ошибка:", e)
    print("Имя функции сохранилось:", charge_card_broken.__name__)



#Примеры:
# Вход: add(3, 5) с @log_calls
#         -> Ожидаемый вывод: [LOG] Вызов 'add' с аргументами (3, 5)
#                            [LOG] Результат: 8
# Вход: add.__name__ Ожидаемый вывод: add (а не wrapper)
# Вход: три вызова greet(...) greet.call_count == 3
# Вход: функция падает 2 раза, потом ок Ожидаемый вывод: успех на 3-й попытке
# Вход: функция падает всегда Ожидаемый вывод: пробрасывается последняя ошибка