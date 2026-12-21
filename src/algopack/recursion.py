"""Быстрое возведение в степень: рекурсивно и итеративно, O(log n) умножений."""


def _validate(base: int | float, exponent: int) -> None:
    # bool является подклассом int, поэтому отсекаем его явно
    if isinstance(base, bool) or not isinstance(base, (int, float)):
        raise TypeError("base должен быть int или float")
    if isinstance(exponent, bool) or not isinstance(exponent, int):
        raise TypeError("exponent должен быть int")
    if exponent < 0:
        raise ValueError("exponent должен быть неотрицательным")


def power_recursive(base: int | float, exponent: int) -> int | float:
    """Вернуть base ** exponent (0 ** 0 == 1)."""
    _validate(base, exponent)
    if exponent == 0:
        return 1
    half = power_recursive(base, exponent // 2)
    return half * half * base if exponent % 2 else half * half


def power_iterative(base: int | float, exponent: int) -> int | float:
    """То же самое без рекурсии (разбор битов показателя)."""
    _validate(base, exponent)
    result = 1
    while exponent:
        if exponent % 2:
            result *= base
        exponent //= 2
        if exponent:  # лишний квадрат мог бы переполнить float
            base *= base
    return result
