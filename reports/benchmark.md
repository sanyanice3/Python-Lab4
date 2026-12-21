# Результаты benchmark

Python 3.12.3, Linux; повторов: 5; seed: 42; медиана, секунды.

| Алгоритм | Набор | n | Время, с | Рост к предыдущему n |
|---|---|---:|---:|---:|
| insertion_sort | few_unique | 100 | 0.000071 | — |
| insertion_sort | few_unique | 1000 | 0.008640 | ×121.7 |
| insertion_sort | few_unique | 10000 | 1.242545 | ×143.8 |
| insertion_sort | nearly_sorted | 100 | 0.000007 | — |
| insertion_sort | nearly_sorted | 1000 | 0.000076 | ×10.9 |
| insertion_sort | nearly_sorted | 10000 | 0.001176 | ×15.5 |
| insertion_sort | random | 100 | 0.000107 | — |
| insertion_sort | random | 1000 | 0.013508 | ×126.2 |
| insertion_sort | random | 10000 | 1.494597 | ×110.6 |
| insertion_sort | reversed | 100 | 0.000196 | — |
| insertion_sort | reversed | 1000 | 0.025655 | ×130.9 |
| insertion_sort | reversed | 10000 | 2.805629 | ×109.4 |
| insertion_sort | sorted | 100 | 0.000008 | — |
| insertion_sort | sorted | 1000 | 0.000114 | ×14.3 |
| insertion_sort | sorted | 10000 | 0.001543 | ×13.5 |
| merge_sort | few_unique | 100 | 0.000059 | — |
| merge_sort | few_unique | 1000 | 0.000803 | ×13.6 |
| merge_sort | few_unique | 10000 | 0.013994 | ×17.4 |
| merge_sort | nearly_sorted | 100 | 0.000049 | — |
| merge_sort | nearly_sorted | 1000 | 0.000594 | ×12.1 |
| merge_sort | nearly_sorted | 10000 | 0.007558 | ×12.7 |
| merge_sort | random | 100 | 0.000084 | — |
| merge_sort | random | 1000 | 0.001069 | ×12.7 |
| merge_sort | random | 10000 | 0.017483 | ×16.4 |
| merge_sort | reversed | 100 | 0.000071 | — |
| merge_sort | reversed | 1000 | 0.000832 | ×11.7 |
| merge_sort | reversed | 10000 | 0.008001 | ×9.6 |
| merge_sort | sorted | 100 | 0.000047 | — |
| merge_sort | sorted | 1000 | 0.000742 | ×15.8 |
| merge_sort | sorted | 10000 | 0.010285 | ×13.9 |

## Ожидаемая сложность

При увеличении n в 10 раз:

- O(n²) даёт рост примерно ×100: insertion_sort на random, reversed, few_unique;
- O(n) даёт примерно ×10: insertion_sort на sorted;
- O(n log n) даёт примерно ×13–15: merge_sort на любых наборах;
- nearly_sorted для insertion_sort близок к O(n): инверсий не больше n/100.

На малых n заметны накладные расходы и шум таймера.
