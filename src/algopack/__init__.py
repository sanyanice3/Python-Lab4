"""Алгоритмический мини-пакет."""
from .generators import (few_unique_data, nearly_sorted_data, random_data,
                         reversed_data, sorted_data)
from .priority_queue import EmptyQueueError, PriorityQueue
from .recursion import power_iterative, power_recursive
from .sorting import insertion_sort, merge_sort, quickselect

__all__ = [
    "power_iterative", "power_recursive",
    "insertion_sort", "merge_sort", "quickselect",
    "PriorityQueue", "EmptyQueueError",
    "random_data", "sorted_data", "reversed_data",
    "nearly_sorted_data", "few_unique_data",
]
