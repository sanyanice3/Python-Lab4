"""Очередь с приоритетами на двоичной куче."""
from typing import Any


class EmptyQueueError(IndexError):
    """pop или peek на пустой очереди."""


class PriorityQueue:
    """Меньшее число означает более высокий приоритет.

    При равных приоритетах порядок FIFO. push и pop: O(log n), peek: O(1).
    """

    def __init__(self) -> None:
        self._heap: list[tuple[float, int, Any]] = []
        self._counter = 0

    def push(self, item: Any, priority: int | float) -> None:
        if isinstance(priority, bool) or not isinstance(priority, (int, float)):
            raise TypeError("priority должен быть числом")
        if priority != priority:
            raise ValueError("priority не может быть NaN")
        self._heap.append((priority, self._counter, item))
        self._counter += 1
        self._sift_up(len(self._heap) - 1)

    def peek(self) -> Any:
        if not self._heap:
            raise EmptyQueueError("очередь пуста")
        return self._heap[0][2]

    def pop(self) -> Any:
        item = self.peek()
        last = self._heap.pop()
        if self._heap:
            self._heap[0] = last
            self._sift_down(0)
        return item

    def __len__(self) -> int:
        return len(self._heap)

    def __bool__(self) -> bool:
        return bool(self._heap)

    # Пары (priority, номер) уникальны, поэтому сами элементы не сравниваются
    def _sift_up(self, i: int) -> None:
        heap = self._heap
        while i > 0:
            parent = (i - 1) // 2
            if heap[i][:2] >= heap[parent][:2]:
                break
            heap[i], heap[parent] = heap[parent], heap[i]
            i = parent

    def _sift_down(self, i: int) -> None:
        heap = self._heap
        while (child := 2 * i + 1) < len(heap):
            if child + 1 < len(heap) and heap[child + 1][:2] < heap[child][:2]:
                child += 1
            if heap[i][:2] <= heap[child][:2]:
                break
            heap[i], heap[child] = heap[child], heap[i]
            i = child
