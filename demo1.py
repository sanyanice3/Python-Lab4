"""Демо 1: сортировки и quickselect на разных входах."""
from algopack import insertion_sort, merge_sort, quickselect

cases = {
    "пустой": [],
    "один элемент": [7],
    "отсортированный": [1, 2, 3, 4],
    "обратный": [4, 3, 2, 1],
    "дубликаты": [2, 1, 2, 1],
    "отрицательные": [-3, 0, -10, 5],
}
for name, data in cases.items():
    print(f"{name}: {data} -> {insertion_sort(data)} / {merge_sort(data)}")

words = ["груша", "ёж", "яблоко", "дом", "кот"]
print("по длине:", merge_sort(words, key=len))  # равные по длине не меняются местами
print("по убыванию:", merge_sort([3, 1, 2], key=lambda x: -x))
print("медиана:", quickselect([9, 1, 8, 2, 5], 2))

try:
    merge_sort([1, "a"])
except TypeError as error:
    print("TypeError:", error)