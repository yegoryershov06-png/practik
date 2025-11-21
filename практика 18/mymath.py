
"""
Мой личный модуль
Лабораторная работа №18. Задание 1
"""

def module_info():
    """Возвращает описание модуля"""
    return __doc__.strip()

def is_prime(n):
    """Проверяет, простое ли число"""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def factorial(n):
    """Считает факториал (итеративно, без рекурсии)"""
    if n < 0:
        return None
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

def reverse_string(s):
    """Переворачивает строку"""
    return s[::-1]

def hello(name="друг"):
    """Персональное приветствие"""
    print(f"Привет, {name}! Это мой модуль — ты молодец, что его запускаешь!")
