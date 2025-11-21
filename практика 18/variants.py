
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
