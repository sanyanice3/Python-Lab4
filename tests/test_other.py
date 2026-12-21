import pytest

import algopack as ap

GENERATORS = [ap.random_data, ap.sorted_data, ap.reversed_data,
              ap.nearly_sorted_data, ap.few_unique_data]


@pytest.mark.parametrize("power", [ap.power_recursive, ap.power_iterative])
def test_power(power):
    for base in (-3, 0, 2, 1.5):
        for exponent in range(12):
            assert power(base, exponent) == base ** exponent
    with pytest.raises(ValueError):
        power(2, -1)
    for args in [(2, 1.5), ("2", 3), (True, 2), (2, False)]:
        with pytest.raises(TypeError):
            power(*args)


@pytest.mark.parametrize("generate", GENERATORS)
def test_generators(generate):
    assert generate(200, seed=7) == generate(200, seed=7)
    assert generate(200, seed=7) != generate(200, seed=8)
    assert generate(0) == []
    assert len(generate(1)) == 1
    with pytest.raises(ValueError):
        generate(-1)


def test_generator_shapes():
    data = ap.sorted_data(100, 1)
    assert data == sorted(data)
    assert ap.reversed_data(100, 1) == data[::-1]
    assert sorted(ap.nearly_sorted_data(100, 1)) == data
    assert len(set(ap.few_unique_data(1000))) <= 10


def test_queue():
    queue = ap.PriorityQueue()
    assert not queue and len(queue) == 0
    for item, priority in [("c", 3), ("a", 1), ("b1", 2), ("z", -1), ("b2", 2)]:
        queue.push(item, priority)
    assert queue and len(queue) == 5
    assert queue.peek() == "z" and len(queue) == 5
    assert [queue.pop() for _ in range(5)] == ["z", "a", "b1", "b2", "c"]


@pytest.mark.parametrize("operation", ["pop", "peek"])
def test_empty_queue(operation):
    with pytest.raises(ap.EmptyQueueError):
        getattr(ap.PriorityQueue(), operation)()
