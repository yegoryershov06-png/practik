# Практическая работа №18
# Задание 2. Все 10 вариантов в одном модуле
# Великий стиль

module_code = '''
"""
Модуль со всеми 10 вариантами лабораторной №18
Для настоящих королей Python
"""

def filter_not_equal(arr, k):
    """Вариант 1: оставляем только элементы ≠ K"""
    return [x for x in arr if x != k]

def insert_sorted(arr, k):
    """Вариант 2: вставка K в отсортированный список"""
    result = arr[:]
    for i in range(len(result)):
        if k <= result[i]:
            result.insert(i, k)
            return result
    result.append(k)
    return result

def fill_list(n, k):
    """Вариант 3: создаём список из n элементов со значением k"""
    return [k] if n <= 0 else [k] * n

def count_greater_than(arr, k):
    """Вариант 4: считаем сколько элементов > k"""
    return sum(1 for x in arr if x > k)

def sum_less_than(arr, k):
    """Вариант 5: сумма элементов < k"""
    return sum(x for x in arr if x < k)

def multiply_elements(arr):
    """Вариант 6: произведение всех элементов"""
    if not arr:
        return 0
    res = 1
    for x in arr:
        res *= x
    return res

def remove_by_index(arr, k):
    """Вариант 7: удаляем элемент по индексу k"""
    result = arr[:]
    if 0 <= k < len(result):
        result.pop(k)
    return result

def replace_not_equal(arr, k, m):
    """Вариант 8: заменяем все ≠ k на m"""
    return [m if x != k else x for x in arr]

def find_max(arr):
    """Вариант 9: находим максимум"""
    return max(arr) if arr else None

def count_max_elements(arr):
    """Вариант 10: считаем сколько раз встречается максимум"""
    if not arr:
        return 0
    mx = max(arr)
    return arr.count(mx)
'''

# Создаём модуль
with open('variants.py', 'w', encoding='utf-8') as f:
    f.write(module_code)

print("Модуль variants.py успешно создан!\n")
print("=" * 60)

import variants

print("ДЕМОНСТРАЦИЯ ВСЕХ 10 ВАРИАНТОВ\n")

test = [2, 5, 8, 3, 5, 1, 9, 5, 7]
sorted_test = [1, 3, 5, 7, 9]
dup_max = [2, 8, 8, 3, 8, 1, 5]

print("1. Оставить только ≠ 5 →", variants.filter_not_equal(test, 5))
print("2. Вставить 6 в отсортированный →", variants.insert_sorted(sorted_test, 6))
print("3. Список из 7 пятёрок →", variants.fill_list(7, 5))
print("4. Сколько элементов > 4 →", variants.count_greater_than(test, 4))
print("5. Сумма элементов < 6 →", variants.sum_less_than(test, 6))
print("6. Произведение [2,3,4] →", variants.multiply_elements([2,3,4]))
print("7. Удалить элемент с индексом 2 →", variants.remove_by_index(test, 2))
print("8. Заменить ≠ 5 на 0 →", variants.replace_not_equal(test, 5, 0))
print("9. Максимум в списке →", variants.find_max(test))
print("10. Сколько восьмёрок (максимумов) →", variants.count_max_elements(dup_max))

print("\n" + "=" * 60)
