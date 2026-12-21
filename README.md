# algopack

Лабораторная работа 4.
## Установка и запуск

    python -m venv .venv
    source .venv/bin/activate        # Windows: .venv\Scripts\activate
    pip install ".[test]"
    pytest
    algopack-benchmark --out reports

## Пример

    from algopack import merge_sort, PriorityQueue, power_recursive

    merge_sort([3, -1, 2])           # [-1, 2, 3]
    power_recursive(2, 10)           # 1024
    q = PriorityQueue()
    q.push("задача", priority=1)
    q.pop()                          # "задача"

## Состав

- Рекуррентная задача: быстрая степень (`power_recursive`, `power_iterative`).
  Основание int или float, показатель int >= 0; иначе TypeError или ValueError.
- Сортировки: `insertion_sort` O(n²), `merge_sort` O(n log n). Обе устойчивы,
  поддерживают `key`, возвращают новый список.
- `quickselect(items, k)`: k с нуля, в среднем O(n), в худшем O(n²).
- `PriorityQueue`: меньшее число важнее, равные приоритеты идут по FIFO.
  `pop` и `peek` на пустой очереди вызывают `EmptyQueueError` (наследник IndexError).
- Генераторы с `seed`: случайный, отсортированный, обратный, почти
  отсортированный, с дубликатами.

## Неверные типы

Сортировки принимают только list и вызывают TypeError для других типов и для
несравнимых значений. NaN не поддерживается. Список из одного элемента не
сравнивается ни с чем, поэтому тип элемента не проверяется.

## Ограничение рекурсии Python

Глубина стека ограничена (в CPython обычно 1000, см. `sys.getrecursionlimit()`),
при превышении возникает RecursionError. `power_recursive` делит показатель
пополам, поэтому глубина равна примерно `exponent.bit_length() + 1`, и на
практике предел недостижим. У `merge_sort` глубина около log₂ n. Увеличивать
лимит не нужно. Огромные степени раньше упрутся в память и время (int) или в
OverflowError (float).
