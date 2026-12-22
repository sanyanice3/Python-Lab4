"""Демо 2: очередь, генераторы и быстрая степень."""
from algopack import (EmptyQueueError, PriorityQueue, few_unique_data,
                      nearly_sorted_data, power_iterative, power_recursive,
                      random_data, reversed_data, sorted_data)

queue = PriorityQueue()
for task, priority in [("отчёт", 2), ("баг", 1), ("почта", 2)]:
    queue.push(task, priority)
print("первый:", queue.peek(), "| всего:", len(queue))
while queue:
    print("взяли:", queue.pop())  # при равных приоритетах FIFO
try:
    queue.pop()
except EmptyQueueError as error:
    print("EmptyQueueError:", error)

for generate in (random_data, sorted_data, reversed_data,
                 nearly_sorted_data, few_unique_data):
    print(f"{generate.__name__}: {generate(10, seed=5)}")
print("тот же seed даёт то же самое:", random_data(10, 5) == random_data(10, 5))

print("степень:", power_recursive(3, 5), power_iterative(1.5, 2))
for args in [(2, -1), (2, 1.5)]:
    try:
        power_recursive(*args)
    except (TypeError, ValueError) as error:
        print(f"{type(error).__name__}: {error}")