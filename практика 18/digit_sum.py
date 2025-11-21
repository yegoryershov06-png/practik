
"""
Модуль для поиска числа с максимальной суммой цифр
Лабораторная работа №18. Задание 3
"""

def sum_of_digits(number):
    """Сумма цифр числа (работает с отрицательными)"""
    return sum(int(d) for d in str(abs(number)))


def find_number_with_max_digit_sum(numbers):
    """Возвращает число с максимальной суммой цифр и саму сумму"""
    if not numbers:
        return None, None

    max_sum = -1
    result_number = None

    for num in numbers:
        current = sum_of_digits(num)
        if current > max_sum:
            max_sum = current
            result_number = num

    return result_number, max_sum
