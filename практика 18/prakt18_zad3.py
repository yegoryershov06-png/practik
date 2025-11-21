# Практическая работа №18
# Задание 3. Число с максимальной суммой цифр

module_code = '''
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
'''

with open('digit_sum.py', 'w', encoding='utf-8') as f:
    f.write(module_code)

print("Модуль digit_sum.py успешно создан!\n")
print("=" * 60)

import digit_sum

print("Поиск числа с максимальной суммой цифр\n")

numbers = [123, 456, 789, 100, 55, 999, 1024, 7, 88]

print("Исходный список чисел:")
for i, num in enumerate(numbers, 1):
    print(f"  {i}. {num} (сумма цифр: {digit_sum.sum_of_digits(num)})")

print("\nРезультат:")
result_number, max_digit_sum = digit_sum.find_number_with_max_digit_sum(numbers)
print(f"Число с максимальной суммой цифр: {result_number}")
print(f"Сумма его цифр: {max_digit_sum}")

print("\nВсе числа с максимальной суммой цифр:")
max_sum = digit_sum.sum_of_digits(result_number)
for num in numbers:
    if digit_sum.sum_of_digits(num) == max_sum:
        print(f"  {num} (сумма цифр: {max_sum})")

print("\nДополнительные примеры:\n")

test1 = [-123, 456, -789, 100]
r1, s1 = digit_sum.find_number_with_max_digit_sum(test1)
print(f"Пример 1: {test1}")
print(f"Результат: {r1} (сумма цифр: {s1})")

test2 = [1, 5, 9, 3, 7]
r2, s2 = digit_sum.find_number_with_max_digit_sum(test2)
print(f"\nПример 2: {test2}")
print(f"Результат: {r2} (сумма цифр: {s2})")

test3 = [100, 200, 300, 999, 1000]
r3, s3 = digit_sum.find_number_with_max_digit_sum(test3)
print(f"\nПример 3: {test3}")
print(f"Результат: {r3} (сумма цифр: {s3})")

print("\n" + "=" * 60)