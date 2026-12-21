"""Сортировки и quickselect.

Общий контракт: на вход подаётся list, он не изменяется, возвращается новый
список по возрастанию. key -- функция одного аргумента, вызывается один раз
на элемент. TypeError: items не list, key не вызываемый или значения нельзя
сравнить (например, 1 и "a"). float("nan") не поддерживается.
Списки из 0 или 1 элемента не требуют сравнений.
"""
import random
from collections.abc import Callable
from typing import Any

Key = Callable[[Any], Any] | None


def _decorate(items: list, key: Key) -> list[tuple[Any, Any]]:
    """Проверить аргументы и построить пары (ключ, элемент)."""
    if not isinstance(items, list):
        raise TypeError("items должен быть списком")
    if key is not None and not callable(key):
        raise TypeError("key должен быть вызываемым объектом")
    return [(x if key is None else key(x), x) for x in items]


def insertion_sort(items: list, *, key: Key = None) -> list:
    """Устойчивая сортировка вставками: O(n^2), на отсортированном O(n)."""
    data = _decorate(items, key)
    for i in range(1, len(data)):
        current = data[i]
        j = i - 1
        while j >= 0 and current[0] < data[j][0]:
            data[j + 1] = data[j]
            j -= 1
        data[j + 1] = current
    return [value for _, value in data]


def merge_sort(items: list, *, key: Key = None) -> list:
    """Устойчивая сортировка слиянием: O(n log n), память O(n)."""
    return [value for _, value in _merge_sort(_decorate(items, key))]


def _merge_sort(data: list) -> list:
    if len(data) <= 1:
        return data
    middle = len(data) // 2
    left, right = _merge_sort(data[:middle]), _merge_sort(data[middle:])
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # при равенстве берём левый элемент: это обеспечивает устойчивость
        if right[j][0] < left[i][0]:
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quickselect(items: list, k: int, *, key: Key = None) -> Any:
    """Вернуть k-й по возрастанию элемент (k с нуля), в среднем O(n).

    TypeError, если k не int; IndexError, если k вне диапазона.
    """
    data = _decorate(items, key)
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k должен быть int")
    if not 0 <= k < len(data):
        raise IndexError("k вне диапазона")
    while True:
        pivot = random.choice(data)[0]
        less = [p for p in data if p[0] < pivot]
        greater = [p for p in data if pivot < p[0]]
        not_greater = len(data) - len(greater)
        if k < len(less):
            data = less
        elif k >= not_greater:
            data, k = greater, k - not_greater
        else:
            equal = [p for p in data if not p[0] < pivot and not pivot < p[0]]
            return equal[k - len(less)][1]
