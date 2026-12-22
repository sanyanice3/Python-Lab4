# Результаты benchmark

Python 3.15.2, Darwin; повторов: 5; seed: 42; медиана, секунды.

| Алгоритм | Набор | n | Время, с | Рост к предыдущему n |
|---|---|---:|---:|---:|
| insertion_sort | few_unique | 100 | 0.000073 | — |
| insertion_sort | few_unique | 1000 | 0.006426 | ×88.0 |
| insertion_sort | few_unique | 10000 | 0.832733 | ×129.6 |
| insertion_sort | nearly_sorted | 100 | 0.000007 | — |
| insertion_sort | nearly_sorted | 1000 | 0.000068 | ×9.7 |
| insertion_sort | nearly_sorted | 10000 | 0.000832 | ×12.2 |
| insertion_sort | random | 100 | 0.000099 | — |
| insertion_sort | random | 1000 | 0.007560 | ×76.4 |
| insertion_sort | random | 10000 | 0.989911 | ×130.9 |
| insertion_sort | reversed | 100 | 0.000156 | — |
| insertion_sort | reversed | 1000 | 0.015270 | ×97.9 |
| insertion_sort | reversed | 10000 | 1.835558 | ×120.2 |
| insertion_sort | sorted | 100 | 0.000007 | — |
| insertion_sort | sorted | 1000 | 0.000066 | ×9.4 |
| insertion_sort | sorted | 10000 | 0.000799 | ×12.1 |
| merge_sort | few_unique | 100 | 0.000061 | — |
| merge_sort | few_unique | 1000 | 0.000861 | ×14.1 |
| merge_sort | few_unique | 10000 | 0.009568 | ×11.1 |
| merge_sort | nearly_sorted | 100 | 0.000044 | — |
| merge_sort | nearly_sorted | 1000 | 0.000536 | ×12.2 |
| merge_sort | nearly_sorted | 10000 | 0.006583 | ×12.3 |
| merge_sort | random | 100 | 0.000070 | — |
| merge_sort | random | 1000 | 0.000820 | ×11.7 |
| merge_sort | random | 10000 | 0.010679 | ×13.0 |
| merge_sort | reversed | 100 | 0.000049 | — |
| merge_sort | reversed | 1000 | 0.000618 | ×12.6 |
| merge_sort | reversed | 10000 | 0.007070 | ×11.4 |
| merge_sort | sorted | 100 | 0.000044 | — |
| merge_sort | sorted | 1000 | 0.000543 | ×12.3 |
| merge_sort | sorted | 10000 | 0.006528 | ×12.0 |

## Ожидаемая сложность

При увеличении n в 10 раз:

- O(n²) даёт рост примерно ×100: insertion_sort на random, reversed, few_unique;
- O(n) даёт примерно ×10: insertion_sort на sorted;
- O(n log n) даёт примерно ×13–15: merge_sort на любых наборах;
- nearly_sorted для insertion_sort близок к O(n): инверсий не больше n/100.

На малых n заметны накладные расходы и шум таймера.
