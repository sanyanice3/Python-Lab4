import pytest

from algopack import insertion_sort, merge_sort, quickselect

SORTS = [insertion_sort, merge_sort]
CASES = [[], [1], [1, 2, 3], [3, 2, 1], [2, 1, 2, 1], [-3, 5, -10, 0], [1.5, -2, 0]]


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize("data", CASES)
def test_sorts_and_keeps_input(sort, data):
    original = data.copy()
    result = sort(data)
    assert result == sorted(original)
    assert data == original
    assert result is not data


@pytest.mark.parametrize("sort", SORTS)
def test_key_and_stability(sort):
    data = [("b", 2), ("a", 1), ("c", 2), ("d", 1)]
    assert sort(data, key=lambda p: p[1]) == [("a", 1), ("d", 1), ("b", 2), ("c", 2)]


@pytest.mark.parametrize("sort", SORTS)
@pytest.mark.parametrize("bad", [None, "abc", (2, 1), [1, "a"]])
def test_wrong_type(sort, bad):
    with pytest.raises(TypeError):
        sort(bad)


def test_quickselect():
    data = [5, -1, 3, 3, 0]
    assert [quickselect(data, k) for k in range(5)] == [-1, 0, 3, 3, 5]
    assert data == [5, -1, 3, 3, 0]
    for bad_k in (-1, 5):
        with pytest.raises(IndexError):
            quickselect(data, bad_k)
