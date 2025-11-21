# Практическая работа №18
# Задание 1. Создание модуля

module_code = '''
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
'''

# Создаём файл модуля
with open('mymath.py', 'w', encoding='utf-8') as f:
    f.write(module_code)

print("Модуль mymath.py успешно создан!\n")
print("="*50)

# Подключаем и тестируем
import mymath

print(mymath.module_info())
print("\nТестируем функции:\n")

print("Простые числа до 30:")
for n in range(2, 31):
    if mymath.is_prime(n):
        print(n, end=" ")
print("\n")

print("Факториалы:")
for i in range(10):
    fact = mymath.factorial(i)
    print(f"{i}! = {fact if fact is not None else 'не определён'}")

print("\nПеревёрнутые слова:")
words = ["python", "программирование", "модуль", "красава"]
for w in words:
    print(f"{w} → {mymath.reverse_string(w)}")

mymath.hello()