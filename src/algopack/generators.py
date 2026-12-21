"""Воспроизводимые наборы целых чисел: один seed даёт один результат."""
import random


def _check(n: int) -> None:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n должен быть int")
    if n < 0:
        raise ValueError("n должен быть неотрицательным")


def random_data(n: int, seed: int = 0) -> list[int]:
    _check(n)
    rng = random.Random(seed)
    return [rng.randint(-n, n) for _ in range(n)]


def sorted_data(n: int, seed: int = 0) -> list[int]:
    _check(n)
    rng = random.Random(seed)
    result, value = [], -n
    for _ in range(n):
        value += rng.randint(0, 2)
        result.append(value)
    return result


def reversed_data(n: int, seed: int = 0) -> list[int]:
    return sorted_data(n, seed)[::-1]


def nearly_sorted_data(n: int, seed: int = 0) -> list[int]:
    """Отсортированный набор, в котором сделано max(1, n // 100) обменов соседей."""
    data = sorted_data(n, seed)
    rng = random.Random(seed + 1)
    if n > 1:
        for _ in range(max(1, n // 100)):
            i = rng.randrange(n - 1)
            data[i], data[i + 1] = data[i + 1], data[i]
    return data


def few_unique_data(n: int, seed: int = 0) -> list[int]:
    """Много дубликатов: не более 10 различных значений."""
    _check(n)
    rng = random.Random(seed)
    return [rng.randint(-5, 4) for _ in range(n)]
